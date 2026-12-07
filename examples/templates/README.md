# JoomCraft Starter

Original standalone site template fixture based on the Editorial design direction. Not production-ready; Joomla 5.4 and 6.x are intended targets only.

## Package

Requires Python 3.9+; from repository root:

    python3 examples/templates/build.py --output /tmp/joomcraft-starter.zip

Choose a new output filename if the archive already exists. The builder checks its explicit inventory and packages the root LICENSE with the template. It does not install Joomla. No packaged release is published yet.

## Runtime verification (pending)

On a disposable Joomla instance, install the ZIP, assign the template style to test menu items, publish a menu module to navigation and optional modules to header, sidebar and footer. Test real articles, category pages, messages, forms, keyboard navigation, RTL, narrow screens and access roles. Verify stylesheet URL and status, upgrade/uninstall and error/offline/component-only behavior. Restore the previous template style before uninstalling.

Known gaps: no custom error/offline/component-only layouts; fallback unverified. No Bootstrap dependency or comprehensive styling for core/third-party widgets. No override fixture yet. No runtime, browser or accessibility conformance claims.

Developer: Joomla! Türkiye — https://joomlatr.org — info@joomlatr.org.


## Design library — original showcase templates

| Template | Design direction |
| --- | --- |
| [Editorial](joomcraft-editorial/) | Fieldnotes: serif masthead, lead story, editorial grid |
| [Institutional](joomcraft-institutional/) | Civic Studio: clear service hierarchy and high-contrast lead panel |
| [Documentation](joomcraft-documentation/) | Workshop Docs: dedicated navigation rail and technical reading layout |

Build each archive from a reviewed checkout using:

    python3 examples/templates/build.py --template editorial --output /tmp/joomcraft-editorial.zip

Use institutional or documentation for the other packages. Native template manifests, local Web Asset Manager styles and en-GB/tr-TR template strings are included with GPL v2 LICENSE. No third-party image/font assets, external services or hardcoded article markup in template PHP. The ZIP installs a template only, not example content.

Separate synthetic English content is provisioned by the guarded JoomLab fixture (empty disposable DB only). It uses Joomla content, featured mappings, menu routes and native menu/custom modules. Direct fixture inserts are not a supported production content import, nor tests of administrator content-save or ACL lifecycle. The site-name remains JoomLab Fixture; design-specific labels come from content. Template strings are bilingual; Turkish content sample, RTL, category/pagination stress, forms, upgrade/uninstall and independent visual review remain pending.

CI builds reproducible archives and runs six isolated template/CMS combinations, with homepage browser checks at eight widths and article menu routes/screenshots at 375 and 1440. The workflow provides review-only artifacts; no public release or deployment. Actual results and screenshot review are pending.

Developer: Joomla! Türkiye — https://joomlatr.org.
