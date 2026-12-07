"""Exercise the actual Joomla administrator save path in a disposable lab."""
from urllib.parse import parse_qs, urljoin, urlsplit

FIELD = 'input[name="jform[params][message]"]'
INVALID = "Use at most 500 characters of single-line plain text without control characters."
SAMPLE = '5 < 10 & 10 > 5 — "JoomCraft" <em>literal text</em>'


def audit(base, password, module_id):
    """Return only named checks; never capture credentials or admin pages."""
    origin = urlsplit(base)
    if origin.scheme != "http" or origin.hostname != "127.0.0.1" or not origin.port or origin.username:
        raise ValueError("Expected a disposable loopback lab")
    if not isinstance(module_id, int) or module_id < 1:
        raise ValueError("Expected fixture module ID")
    from playwright.sync_api import sync_playwright

    results = []
    step = "administrator login"
    diagnostics = {}

    def passed(name):
        results.append({"name": name, "status": "pass"})

    def ensure(condition):
        if not condition:
            raise RuntimeError("Fixture assertion failed")

    def route(request_route):
        target = urlsplit(request_route.request.url)
        if (target.scheme, target.netloc) == (origin.scheme, origin.netloc):
            request_route.continue_()
        else:
            request_route.abort()

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            admin = browser.new_context(service_workers="block", accept_downloads=False)
            guest = browser.new_context(service_workers="block", accept_downloads=False)
            try:
                admin.route("**/*", route)
                guest.route("**/*", route)
                page = admin.new_page()
                visitor = guest.new_page()
                page.set_default_timeout(15000)
                visitor.set_default_timeout(15000)
                endpoint = base + "/administrator/index.php"
                edit = endpoint + f"?option=com_modules&task=module.edit&client_id=0&id={module_id}"
                page.goto(endpoint, wait_until="load", timeout=30000)
                page.locator('#form-login input[name="username"]').fill("joomlabadmin")
                page.locator('#form-login input[name="passwd"]').fill(password)
                with page.expect_navigation(wait_until="load", timeout=30000):
                    page.locator("#btn-login-submit").click()
                page.locator("#form-login").wait_for(state="detached")
                ensure(urlsplit(page.url).netloc == origin.netloc)
                passed(step)

                def record_page(response):
                    # Fixed vocabulary only; no URLs, tokens, form values or page bodies.
                    query = parse_qs(urlsplit(page.url).query)
                    diagnostics.update({
                        "http_status": response.status if response else None,
                        "modules_component": query.get("option") == ["com_modules"],
                        "module_view": query.get("view") == ["module"],
                        "login_form": page.locator("#form-login").count(),
                        "module_list": page.locator("#moduleList").count(),
                        "module_form": page.locator("#module-form").count(),
                        "message_field": page.locator(FIELD).count(),
                        "error_alerts": page.locator('joomla-alert[type="danger"], .alert-danger').count(),
                    })

                def reopen():
                    # The native module.edit controller performs checkout and holds
                    # the record in the session. Do not bypass that controller.
                    response = page.goto(edit, wait_until="domcontentloaded", timeout=30000)
                    record_page(response)
                    ensure(response is not None and response.ok)
                    page.locator("#module-form").wait_for(state="attached")
                    page.locator(FIELD).wait_for(state="attached")
                    # Joomla 5 uses the record ID in the form action; Joomla 6
                    # additionally renders a hidden jform[id]. Check the action
                    # on both versions instead of requiring a version-specific field.
                    form = page.locator("#module-form")
                    action = urlsplit(urljoin(page.url, form.get_attribute("action") or ""))
                    query = parse_qs(action.query)
                    diagnostics["form_record_matches"] = (
                        (action.scheme, action.netloc) == (origin.scheme, origin.netloc)
                        and action.path == "/administrator/index.php"
                        and query.get("option") == ["com_modules"]
                        and query.get("id") == [str(module_id)])
                    ensure(diagnostics["form_record_matches"])
                    id_field = form.locator('input[name="jform[id]"]')
                    if id_field.count():
                        ensure(id_field.count() == 1 and id_field.input_value() == str(module_id))

                def submit(value):
                    # Submit the real form and CSRF token, bypassing browser maxlength
                    # intentionally so the server validation is exercised.
                    with page.expect_navigation(wait_until="load", timeout=30000):
                        page.evaluate("""value => {
                            const form = document.getElementById('module-form');
                            const field = form.querySelector('input[name="jform[params][message]"]');
                            field.value = value;
                            let task = form.querySelector('input[name="task"]');
                            if (!task) {
                                task = document.createElement('input');
                                task.type = 'hidden';
                                task.name = 'task';
                                form.append(task);
                            }
                            task.value = 'module.apply';
                            setTimeout(() => HTMLFormElement.prototype.submit.call(form), 0);
                        }""", value)

                def frontend(expected):
                    response = visitor.goto(base + "/", wait_until="load", timeout=30000)
                    ensure(response is not None and response.ok)
                    notice = visitor.locator(".mod-joomcraft-notice p")
                    ensure(notice.count() == 1 and notice.text_content() == expected)
                    ensure(notice.locator("em").count() == 0)

                step = "notice administrator form available"
                reopen()
                passed(step)
                step = "notice form save and reopen preserves literal text"
                submit(SAMPLE)
                reopen()
                ensure(page.locator(FIELD).input_value() == SAMPLE)
                passed(step)
                step = "notice guest rendering preserves escaped literal text"
                frontend(SAMPLE)
                passed(step)
                for name, value in (("over-limit", "x" * 501), ("control character", "line\u0085break")):
                    step = "notice server rejects " + name
                    submit(value)
                    page.get_by_text(INVALID, exact=False).first.wait_for(state="visible")
                    frontend(SAMPLE)
                    reopen()
                    ensure(page.locator(FIELD).input_value() == SAMPLE)
                    passed(step)
                step = "notice empty text restores default after form save"
                submit("")
                diagnostics["empty_value_validation_error"] = page.get_by_text(INVALID, exact=False).count() > 0
                ensure(not diagnostics["empty_value_validation_error"])
                reopen()
                diagnostics["empty_value_reopened"] = page.locator(FIELD).input_value() == ""
                ensure(diagnostics["empty_value_reopened"])
                frontend("Welcome to JoomCraft.")
                passed(step)
            finally:
                guest.close()
                admin.close()
                browser.close()
    except Exception as exc:
        results.append({"name": step, "status": "fail", "error_type": type(exc).__name__,
                        "page_diagnostics": diagnostics})
    return results
