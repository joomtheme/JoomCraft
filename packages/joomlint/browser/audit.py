"""Read-only browser audit of a trusted disposable loopback fixture."""
import argparse
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit

WIDTHS = (320, 375, 390, 768, 1024, 1280, 1440, 1920)
HEIGHT = 900
TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]


def origin(url):
    p = urlsplit(url)
    if p.scheme != "http" or p.hostname != "127.0.0.1" or not p.port or p.username or p.password:
        raise ValueError("Only explicit http://127.0.0.1:PORT fixture URLs are allowed")
    return p.scheme, p.hostname, p.port


def same_origin(url, allowed):
    try:
        return origin(url) == allowed
    except ValueError:
        return False


def overflow_px(page):
    data = page.evaluate("""() => ({
        viewport: document.documentElement.clientWidth,
        document: Math.max(document.documentElement.scrollWidth, document.body?.scrollWidth || 0)
    })""")
    return max(0, data["document"] - data["viewport"])


def outcome(report, widths=WIDTHS):
    statuses = [c["status"] for row in report["viewports"] for c in row["checks"]]
    if "fail" in statuses:
        return "fail"
    if (len(report["viewports"]) == len(widths) and not report.get("error_type")
            and all(len(row["checks"]) == 7 for row in report["viewports"])
            and set(statuses) == {"pass"}):
        return "pass"
    return "incomplete"


def audit(url, out, axe_path, executable=None):
    allowed = origin(url)
    out.mkdir(parents=True, exist_ok=False)
    report = {"schema_version": 1, "scope": "loopback-fixture-browser",
              "browser": None, "viewports": [], "outcome": "incomplete",
              "manual_review_required": True}
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            browser = p.chromium.launch(executable_path=executable)
            report["browser"] = browser.version
            for width in WIDTHS:
                row = {"width": width, "height": HEIGHT, "checks": []}
                report["viewports"].append(row)

                def add(name, status, **detail):
                    row["checks"].append(dict(id=name, status=status, **detail))

                context = browser.new_context(viewport={"width": width, "height": HEIGHT},
                                              service_workers="block", reduced_motion="reduce",
                                              accept_downloads=False)
                errors, blocked, http_errors = [], [], []
                try:
                    def route_request(route):
                        if same_origin(route.request.url, allowed):
                            route.continue_()
                        else:
                            blocked.append(1)
                            route.abort()
                    context.route("**/*", route_request)
                    page = context.new_page()
                    page.on("pageerror", lambda _: errors.append(1))
                    page.on("console", lambda msg: errors.append(1) if msg.type == "error" else None)
                    page.on("response", lambda res: http_errors.append(1) if res.status >= 400 and same_origin(res.url, allowed) else None)
                    page.on("requestfailed", lambda req: http_errors.append(1) if same_origin(req.url, allowed) else None)
                    response = page.goto(url, wait_until="load", timeout=20000)
                    ok = bool(response and response.ok and same_origin(page.url, allowed))
                    add("BR-001", "pass" if ok else "fail")
                    if not ok:
                        raise RuntimeError("Fixture navigation failed")
                    page.evaluate("Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 5000))])")
                    overflow = overflow_px(page)
                    add("BR-002", "pass" if overflow <= 1 else "fail", overflow_px=overflow)
                    page.screenshot(path=str(out / f"{width}.png"), animations="disabled", timeout=10000)
                    add("BR-003", "pass", screenshot=f"{width}.png")
                    page.keyboard.press("Tab")
                    focused = page.evaluate("""() => { const el = document.activeElement;
                        return !!(el && el !== document.body && el !== document.documentElement && el.getClientRects().length); }""")
                    # A focused skip link must not obscure the first brand target.
                    # Only the original public showcase markup opts into this extra
                    # geometry check; retain all original first-Tab requirements.
                    skip_geometry = page.evaluate("""() => {
                        const skip = document.querySelector('[data-jc-template] .jc-skip');
                        const brand = document.querySelector('[data-jc-template] .jc-brand');
                        if (!skip || !brand) return null;
                        const a = skip.getBoundingClientRect(), b = brand.getBoundingClientRect();
                        const overlap = Math.max(0, Math.min(a.right,b.right)-Math.max(a.left,b.left)) *
                            Math.max(0,Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top));
                        return {focused: document.activeElement === skip,
                                overlap_area: Math.round(overlap * 10) / 10,
                                brand_width: Math.round(b.width * 10) / 10,
                                brand_height: Math.round(b.height * 10) / 10};
                    }""")
                    focus_ok = focused and (skip_geometry is None or (
                        skip_geometry["focused"] and skip_geometry["overlap_area"] == 0))
                    add("BR-004", "pass" if focus_ok else "fail", scope="first Tab only",
                        skip_geometry=skip_geometry)
                    if axe_path is None or not axe_path.is_file():
                        add("BR-005", "skip", reason="axe-core unavailable")
                    else:
                        page.add_script_tag(path=str(axe_path.resolve()))
                        axe = page.evaluate("""async tags => await Promise.race([
                            axe.run({runOnly: {type: 'tag', values: tags}}),
                            new Promise((_, reject) => setTimeout(() => reject(new Error('axe timeout')), 15000))
                        ])""", TAGS)
                        # Classify offending public fixture elements without logging
                        # arbitrary DOM text, hrefs, IDs, selectors or raw markup.
                        target_kinds = page.evaluate("""violations => {
                            const known = [
                                ['.jc-brand', 'site-brand'],
                                ['.jc-skip', 'skip-link'],
                                ['.jc-nav a', 'navigation-link'],
                                ['.item-title a', 'article-title-link'],
                                ['.readmore a', 'read-more-link'],
                                ['.pagination a', 'pagination-link']
                            ];
                            return violations.map(v => ({
                                id: v.id,
                                kinds: v.nodes.map(n => {
                                    try {
                                        const el = n.target.length === 1 &&
                                            typeof n.target[0] === 'string' &&
                                            document.querySelector(n.target[0]);
                                        if (!el) return 'other';
                                        const match = known.find(([selector]) => el.matches(selector));
                                        return match ? match[1] :
                                            (['A','BUTTON','INPUT','SELECT','TEXTAREA'].includes(el.tagName)
                                                ? el.tagName.toLowerCase() : 'other');
                                    } catch (_) { return 'other'; }
                                })
                            }));
                        }""", axe["violations"])
                        add("BR-005", "fail" if axe["violations"] else "pass",
                            axe_version=axe["testEngine"]["version"],
                            violations=[{"id": v["id"], "impact": v["impact"], "nodes": len(v["nodes"])} for v in axe["violations"]],
                            incomplete_rules=[v["id"] for v in axe["incomplete"]],
                            target_kinds=target_kinds)
                except Exception as exc:
                    add("BR-ERROR", "error", error_type=type(exc).__name__)
                finally:
                    add("BR-006", "fail" if errors else "pass", error_events=len(errors))
                    add("BR-007", "fail" if http_errors or blocked else "pass",
                        same_origin_failure_events=len(http_errors), blocked_requests=len(blocked))
                    context.close()
            browser.close()
    except Exception as exc:
        report["error_type"] = type(exc).__name__
    report["outcome"] = outcome(report)
    (out / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--axe", type=Path)
    parser.add_argument("--chromium-executable")
    args = parser.parse_args()
    result = audit(args.url, args.out, args.axe, args.chromium_executable)
    print(json.dumps(result, indent=2))
    return {"pass": 0, "fail": 1, "incomplete": 2}[result["outcome"]]


if __name__ == "__main__":
    sys.exit(main())
