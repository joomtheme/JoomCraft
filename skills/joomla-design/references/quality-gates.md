# Design quality gates

Manual checklist and future JoomLint input, not an automated tool. Use pass/fail/skip/error/not-applicable with evidence and reasons. Required skipped checks block verified-release claims.

| ID | Check | Evidence |
| --- | --- | --- |
| DSN-001 | Direction matches audience and task | Design brief and page hierarchy review |
| DSN-002 | Consistent typography, spacing and color roles | Computed styles and screenshot review |
| DSN-003 | No fabricated production content | Source and rendered page inspection |
| DSN-004 | Native component, navigation and module behavior retained | Runtime routes and menu assignment checks |
| DSN-005 | Missing, long and multilingual content works | Representative fixtures |
| DSN-006 | No unintended horizontal overflow or overlap | Browser viewport and element evidence |
| DSN-007 | Keyboard, focus and disclosure behavior | Manual keyboard checks |
| DSN-008 | Text and relevant non-text contrast | Measured foreground/background pairs |
| DSN-009 | Semantics, labels and image alternatives | DOM and manual review |
| DSN-010 | Zoom/reflow and text spacing | Manual/browser checks |
| DSN-011 | Forms, errors and state changes remain functional | Runtime interaction tests |
| DSN-012 | Motion respects reduced-motion preference | Emulated preference and interaction test |
| DSN-013 | Asset loading and visual performance | Network/console evidence and measured metrics |
| DSN-014 | Design avoids unjustified repetition and decoration | Screenshot review with specific reasons |

## Proposed viewport matrix

Use CSS-pixel widths 320, 375, 390, 768, 1024, 1280, 1440 and 1920, with documented heights, browser, device scale factor and representative routes. These are project test defaults, not a requirement to implement eight breakpoints. Include real content and test intermediate widths when problems appear.

Check 200% text resizing and WCAG reflow separately; do not treat a screenshot at one width as full compliance evidence. For WCAG 2.2 AA, evaluate applicable contrast, focus, keyboard, reflow and target-size criteria including their exceptions. Normal text generally requires 4.5:1 contrast and large text 3:1; applicable UI graphics and components have separate requirements. Use 44px targets as a preferred usability default, not the universal AA minimum.

## Severity

Blocking: inaccessible critical tasks, broken navigation/form/access behavior, hidden essential content, confirmed serious security defects or required runtime checks failing. Major: significant usability, layout or accessibility failures. Minor: local visual inconsistencies. Advisory: subjective polish suggestions. Explain evidence and impact; do not turn taste into a release blocker.

## References

- https://www.w3.org/TR/WCAG22/
- https://www.w3.org/WAI/WCAG22/Understanding/
- https://www.w3.org/WAI/WCAG22/Understanding/reflow
- https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html

Automated tools and screenshots cannot prove full WCAG conformance.
