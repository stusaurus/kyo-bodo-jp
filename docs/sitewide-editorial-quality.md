# きょうボド全体｜編集デザインの品質改善
2026-12-04 / Draft only. Public Pages is not part of this change.

This first integrated candidate covers the shared shell, home, catalog, scene pages, diagnosis, product detail and the Coyote rules guide. It does not claim 100 bespoke redesigns. Keep the logo, URLs, rule sources, monetization, and browsing and diagnosis behavior. On narrow screens retain the link to the catalog in the main navigation.

Art direction: reference a Japanese tabletop magazine, not a stack of interchangeable cards. Quiet cream and ink typography lead into the content; a restrained red marks an action, not every heading. The home image is a generated editorial scene, labeled as an illustration of play time. The Coyote guide illustration is original generated canyon artwork, not a photo of or an illustration supplied with the product. Product imagery remains sourced from the exact existing offer. The guide retains the static, independent example and the original factual rule references; there is no trial or simulation.

QA: local static build and SEO/link audit (133 pages; 100 game details), regression suite (308 tests and 12 subtests), and six screen types at 320, 390 and 1440 CSS pixels in Chromium and WebKit. The browser journey checks search → Coyote → rules example → return, diagnosis interaction, the exact rendered Coyote affiliate destination and no horizontal scrolling; it uses the same recorded public product data on both versions. Actual iPhone hardware and real analytics events were not tested.

Next: review the integrated direction, improve diagnosis results, scene/list editorial art and density, then adapt existing articles with title-specific images, copy hierarchy and diagrams. Treat Coyote as one benchmark; do not reskin all rules pages blindly. Leave missing primary-source and retail-edition gates intact. Do not merge or deploy the redesign until the editorial/QA review and release decision.

## Second pass: diagnosis results
The selected party size and time limit stay visible at the top. Real merchandise imagery has its own presentation area; below it, verified facts and the reasons for a recommendation are clearly separate. The main action reads the one-minute rules before the less prominent shopping link. Time-fallback cards carry their own qualification, and empty results avoid implying that an exact match exists.

No scoring, ranking, age rules, tracking IDs, merchant URLs or affiliate attributes changed. Compare the prior design and candidate at 320/390/1440 CSS pixels in Chromium and WPE WebKit with the same public catalog and matching product images, checking exact-only, mixed-time, single and empty results, inline rules, detail navigation and two-game comparison. No live GA4 or physical iPhone claim. The GA4 metrics for post-release follow-up are existing detail and purchase click events; an effect cannot be inferred from local checks.
