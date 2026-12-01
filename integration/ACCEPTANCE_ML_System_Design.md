# Acceptance report — ML System Design v0.1

## Passed
- Static HTML: five source sections, 10 labs, 124 native MathML nodes, 16 missing image markers; no duplicate IDs or remote asset src.
- Chromium headless, HTML loaded through Playwright set_content: all five chapter routes; search for Focal Loss and navigation; in-session completion status; export of design document; initial MSE/MAE values, focal gamma=0 and focal weight at gamma=2, cost of error, Levenshtein, TCO; overview at 390 px viewport without horizontal page overflow. No JavaScript page errors or external HTTP requests during these tests.
- Visual inspection of desktop overview and chapter 5.

## Not verified
- Direct file:// and HTTP loopback navigation in this sandbox were blocked by administrator browser policy. Hence tests used the rendered HTML via set_content, not direct file navigation. Persistence across a reload, Firefox, GitHub Pages deployment and all responsive chapter states remain unverified.
- Exact fidelity of each formula/table and all source claims has not been independently audited. Missing original figures must be supplied separately.
- Copyright/licensing is pending. Do not publish source-derived content until rights are confirmed.
