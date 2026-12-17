# Website research and design notes, October 15, 2026

This historical snapshot covers the public website work in October 2026. Counts, test results and design choices describe that point in time. David Garcia directed the work with assistance from Codex and Claude Code. Machine details and local coordination instructions have been omitted.

## Mission And Standard

The founder clarified the public mission on October 15: give power back to humanity. Truth, dignity and sovereignty guide the work, especially in service to people whose voices have been silenced or overlooked. Universal peace is the moral horizon. Help people understand, question and inspect information, strengthen their own judgment, and act with care for one another and the living world. Care explicitly includes land, water and ecosystems. Indigenous Nations visibility, histories, land, sovereignty, language, community work and rights remain a standing priority. Make knowledge welcoming and digestible without weakening its meaning. Attribute communities' own published accounts without implying consultation, permission or endorsement that did not occur.

These are commitments directing the work, not demonstrated guarantees of protection, healing, environmental benefit, consciousness or guaranteed truth. Challenge harmful claims and conduct without dehumanizing people. Accountability requires evidence and fair processes. Do not turn general concerns about power or manipulation into unsupported allegations of universal coordination. Do not publish private personal material or private future project concepts. Truth outranks spectacle. Multiple models can share an error; agreement is not proof. Source claims precisely, preserve uncertainty and make contradictions visible. Product architecture illustrations are explanations, not measured app demonstrations. Core feature status cannot be established by website copy alone. Indigenous identity is not defined by government recognition. Do not merge a people, community, governing body, representative organization, language or census category because the names resemble one another.

## Published state at the time

Published baseline when this handoff was prepared: `5bf1982bb58b96fbb81cf272e5240448d995425e`, PR 14, https://github.com/ZOTHEOS/ZOTHEOS-Web/pull/14. Feature revision: `b302dc809ff77754fbc10a531e063ffeb749c6f1`. Confirm current main before implementation.

PR 14 adds open source-inventory choices, source filters, 40-record browsing, continuation focus and working record deep links. Every name remains in the HTML without JavaScript. Source detail disclosures keep unresolved differences outside the fold. Actual preview checks included 390px phones, 1280px desktop, Appearance through the phone Menu, light and dark controls, Calm motion and Ute search selecting the three distinct federal-list governments.

The measured collection has 457 canonical profiles and 1,287 raw facts, with 1,285 public and two named-person facts held. The source directory has 2,260 records in six differently scoped inventories. These are not counts of distinct Nations:

| Source Inventory | Observed Records | Meaning |
| --- | ---: | --- |
| US federal published names | 577 | January 30, 2026 source states 575; difference unresolved |
| Virginia directory | 11 | Table rows observed October 14 UTC; overlaps federal sources |
| North Carolina directory | 9 | Tribe headings observed October 14 UTC; Catawba statements differ |
| Canadian register groups | 634 | Administrative groups as of December 31, 2024, not 634 governments |
| Canadian First Nation Profiles search | 638 | Search records observed October 12 UTC; landing states 619, unresolved |
| Brazilian census categories | 391 | Named 2022 census leaf categories; not governments |

The US inclusion plan covers 50 state source-discovery scopes. Virginia and North Carolina inventories are preserved, with 48 other state scopes pending. This is a work tracker, not a completeness percentage. Four separate pending lanes cover communities outside recognition lists, Native Hawaiian peoples and communities, Alaska's distinct governments/peoples/villages/organizations, and cross-border or wider US-associated communities. Complete US and worldwide coverage have not been achieved.

There are 1,792 queue tasks after the October 15 source followups. Confirm the queue rather than treating this number as permanent. Canonical identity crosswalks in the two new state inventories remain unreviewed. Five own-site identity links were independently reviewed with AI assistance. No human review, urgent-risk finding or legal recognition adjudication was invented.

PR 14 passed 180 full-suite tests before a final UTC display correction; 56 focused tests passed afterward. Final deterministic build, font, copy, CSP, links, size, contrast, queue, release and game-data checks passed. Three independent AI review records and source receipts are committed in `data/nations/research/batches/2026-10-14-050645*`. They are AI reviews, not human or Nation approvals. Live Vercel status succeeded. Eight production resources matched reviewed bytes in the local publication receipt on October 14 UTC; Fresh browser visual confirmation remains pending because no browser is available in the permitted Computer Use app inventory. The earlier phone and desktop checks retain their original date.

## Website Files

- `index.html`: landing, hero, intro, Appearance, Fusion architecture, mission, footer and translation control.
- `download.html`: release state. The site is prerelease; no fabricated download availability.
- `nations.html`: generated Nations hub.
- `nations/`: generated profiles, countries, regions, source directory, coverage and resources.
- `static/`: self-hosted media, brand assets, fonts and public Nations data.
- `game/index.src.html`: readable game source. `game/build.py` produces `game/index.html`.
- `game/nations.json` and history shards: exported educational data, not a separate factual source.
- `vercel.json`: hosting and page-specific CSP. Inline script edits require synchronized hashes.
- `tools/nations/partials` and `tools/nations/templates`: generated Nations styling, behavior and markup sources. Do not hand edit generated profiles.
- `data/nations/nations.json`: canonical profile contract. Existing source, verification, respect and override workflow controls facts.
- `data/nations/research`: typed inventories, queue, source catalog, receipts, publication holds, inclusion plan and batch records.
- `data/nations/resources.json`, `context_links.json` and `sources/*.context.json`: bounded, source-reviewed public guides and contextual explanations.
- `.vercelignore`: excludes source research, tooling, docs and Markdown from visitor deployment.

## Visual Direction And Existing Preferences

Keep the open, infinite banners. Do not enclose them. The site favors deliberate space, fine open rules, clear hierarchy, upright whole Indigenous names and calm interaction. No em or en dashes in visible copy. Never alter a name to fit a typeface. Indigenous names must not be uppercased or italicized for decoration.

Appearance IDs remain stable:

| ID | User Approved Name | Direction |
| --- | --- | --- |
| default | Sovereign Skeleton | Silver structure with a deeper meaning of foundation and independent judgment |
| maya | Maya Radiance | Deep Maya blue, animated antique gold in Living mode |
| codex | Living Codex | Warm paper and clear reading contrast |
| skeleton | Obsidian Ember | Dark obsidian and deep ambient crimson |

Ambient red is deep and dark, not bright orange or primary red. Existing crimson tokens include #8B1934, #480D1B and #6E0F25 on paper. Maya uses deeper antique gold, bronze and champagne, including #B4873C, #9D6D31, #F1DFB4 and #CDA45E. Living mode has a slow gold sweep; Calm and Still use static equivalents. Preserve all four themes and real contrast. Select controls and their options need matching backgrounds and readable text, including phones.

No loud auto audio, compulsory movement, flashing, drag-only controls or motion needed to understand content. Keyboard, touch, reduced motion, captions/transcripts and static alternatives belong in the design. No external request on Nations pages until a visitor deliberately follows a source link. Translation's third-party service is opt-in.

The owner supplied the intro audio. Preserve `static/zotheos_intro.mp3`, SHA256 `3f0b3db8cccfff2b9c38808076aa30729e501cefc398522a25c5ec281b75aaa5`. The visual run is 8,400ms. The MP3 container measured 8.376 seconds and browser decode 8.338333 seconds in earlier checks; do not claim the encoded file is exactly 8.4 seconds. The owner rejected earlier synthesized intro sounds. Do not replace this audio or its approved branding without a clear new request.

## Games And Learning

The game is live at `/game`. Echo's concrete issues were addressed in earlier PRs: visible hoops, route labels and ball-through-ring scoring. Native Nations, living people, sacred figures and histories are not enemies, collectibles or score rewards. Fictional Stone Face is distinct. Add deeper facts and useful resource links through sourced educational cards, not stereotypes or invented traditions.

The minified engine had only five spare bytes under its size gate at the previous measured build. Re-measure before engine additions. Prefer separate bounded same-origin data or assets rather than silently raising limits. Mechanics changes need an actual issue plus gameplay and accessibility checks.

## Evidence And Removal Rules

Use Nations' own sources first, then Indigenous-led organizations, primary official records, court/UN material and authoritative directories. Fetch and read sources before drafting facts. Respect robots and rate limits, at least three seconds per source host, and source-specific crawl delays. Never use indexed snippets to turn an unread source into verified content. Do not bypass access blocks with alternate domains, proxies or stealth.

Retain actual source URLs, HTTP state/body SHA when measured, observed text, event date, publication date and actual check date as separate fields. Unknown means unknown. A generated animation or model output is not evidence. Government directories do not establish land title or exclusive representation.

Directory holds and canonical holds differ but must both be honored. Named inventory notes bind explicit directory IDs through `scoped_notes`; any held subject suppresses the whole note. Discrepancy links follow their subject's visibility. Composite named resources bind canonical IDs. Do not restore held content automatically. Existing human-only restoration and signing-key rules remain in force.

## Source Followups Published In PR 15

Two bounded source subjects were independently reviewed and published in PR 15. Their source differences remain unresolved exactly as described below; publication does not decide their legal or representation questions.

1. Catawba NC statements: approved commission minutes establish a recognition motion in June 2026. The minutes are dated June 5; the DOA landing says June 6 without a year, and the older directory still describes a petition. Preserve the exact-day discrepancy and unknown legal effective date. Public supporting links identify the actual minutes and page references. The October 14 directory snapshot, nine observed headings and unreviewed identity crosswalks remain unchanged.
2. Chiricahua-identifying communities in Mexico: the freshly read INPI map contains one N'dee/N'nee/Ndé record in Chihuahua with type Sede, meaning a seat. It is not a territory boundary, complete community inventory or proof of a single contemporary government. The existing resource guide links that source and retains three distinct canonical subject bindings. A candidate own-site disallows automated crawling; its content is unread and not used for verified claims.

Directory rows now say Profile Link Pending with a clear explanation: an existing profile may still need a reviewed identity match. No canonical facts, legal recognition decisions or human approvals were added. Source receipts, queue updates and independent review retain their actual check dates and unresolved questions. Do not duplicate, overwrite or silently resolve these subjects. Current work artifacts are in the local steward-2026-10-15 folder attached to this task.

## Verification commands

These checks used Python 3.10 from the root of the website repository.

```text
py -3.10 tools/nations_build.py
py -3.10 tools/nations_build.py --check
py -3.10 tools/nations_research.py validate
py -3.10 -m pytest tools/tests -q -p no:cacheprovider
py -3.10 tools/csp_sync.py --check
py -3.10 tools/lint_copy.py
py -3.10 tools/fonts_check.py
py -3.10 tools/game_nations.py --check
py -3.10 tools/release_switch.py --check
```

## Latest US Histories And Mobile Batch, October 15

The owner's current assignment is US Nations coverage, deeper histories from their own sources and a
mobile directory check, then publication. This branch adds five attributed history layers and four own
resource links across Southern Ute and the Ute Indian Tribe. Historical accounts and dated legal positions
remain distinct from current title, jurisdiction or case outcomes. Canonical facts, their check dates,
identity crosswalks, holds and human-review receipts are unchanged. Nanticoke Lenni-Lenape current-site
ownership and its history draft remain pending after a real HTTP500 at the older published host's robots.
The queue records the failure and backoff; no denial was bypassed or official website guessed.

On phones, name search now immediately follows the short introduction. Source filtering comes after
the query; full definitions remain in an expandable native guide. All 2,272 static source records,
element IDs, scripts and styles are preserved. Actual desktop-browser phone viewport checks are recorded
separately from static tests and from physical-device testing. US and worldwide coverage remain incomplete.

## Design questions raised during review

The review raised four questions for future work.

- How can new motion graphics respect cultural boundaries while community review is pending?
- Can a recording of the programmed animation convey the idea without generating new imagery?
- Which first impressions or conflicting descriptions could confuse a visitor?
- Does the walkthrough show how each council role builds on the earlier drafts?

The proposed animations were design studies. Any description of desktop behavior still required separate verification.

## Follow-up research

PR18 is published at main e7d94b60c7a6237abdeeb9d3f32155c180c1c69e. The next website branch is
codex/us-next-histories-2026-10-15, starting from that commit. Codex owns Nations evidence integration,
the shared context reading styles, generated pages, review and publication for this batch. It adds
bounded own-source histories to three existing profiles: Ute Mountain Ute, Fort Sill Apache and Catawba.
It does not claim complete US coverage or new canonical facts. The recorded sources and source-year
uncertainties control the copy, including the pending Catawba 1951/1959 discrepancy.
