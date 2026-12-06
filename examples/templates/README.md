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
