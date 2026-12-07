# JoomCraft showcase — review only

A static English/Turkish gallery from actual Joomla browser evidence. No PHP execution, live demo, release or deployment. The implementation is original and uses local CSS and CI screenshots, not Hallmark source or images.

The evidence manifest pins run [47845212543](https://github.com/joomtheme/JoomCraft/actions/runs/47845212543), source `21998e7645d1845704ce319e6268cec01e8d224a` and the 12 displayed screenshot SHA-256 values. The builder refuses incomplete, failing or mismatched runtime evidence and broken local links. All six fixture reports are required; displayed screenshots are from Joomla 6.2.2. CI downloads the approved run with read-only actions access, checks reproducibility, and audits the two language homepages. Review-only artifacts, no Pages or release permissions. Retention expiry is a deliberate blocker: select and review a new successful evidence run rather than substituting images.

From a reviewed checkout with GitHub CLI access:

    gh run download 47845212543 --pattern 'showcase-*' --dir /tmp/joomcraft-evidence
    python3 showcase/build.py --evidence /tmp/joomcraft-evidence --out /tmp/joomcraft-gallery
    python3 -m http.server 8765 --bind 127.0.0.1 --directory /tmp/joomcraft-gallery

Open http://127.0.0.1:8765/ or /tr/. No network assets, no tracking, no server-side forms. GitHub evidence links may require authentication. Links in the site reference the tested source revision rather than moving main. See the [visual review](../docs/release/showcase-visual-review.md) and [alpha plan](../docs/release/alpha-completion-plan.md). Full gallery detail-page accessibility, independent design review, security triage, and public deployment approval remain pending.
