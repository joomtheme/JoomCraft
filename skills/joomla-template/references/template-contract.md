# Native template contract

A standalone site template needs a stable name, root templateDetails.xml, index.php, declared language resources and assets. Optional error.php, offline.php and component.php require implementation or verified fallback before production use. Child templates have separate inheritance rules.

Use type=template and client=site; declare template files, positions and media destination templates/site/<element>. Keep registry file in the template and public assets in media. Use the document renderer for native output. Test actual asset URLs and HTTP status; JSON validity is not runtime proof. Use native language files and logical CSS properties. Package manifest at ZIP root, include applicable license and exclude secrets.

Primary references:
- https://manual.joomla.org/docs/5.4/building-extensions/templates/template-details-file/
- https://manual.joomla.org/docs/5.4/general-concepts/web-asset-manager/
- https://manual.joomla.org/docs/5.4/general-concepts/multilingual/language-files/
- https://manual.joomla.org/versions/

Use exact target release documentation and installed source for API signatures.
