# Nations coverage and research queue

This sidecar extends the existing Nations system. `../nations.json` remains the published profile contract.
The existing `../sources/` compiler, independent verification and respect-review files, assembler overrides,
weekly source checks, publication gates and takedown policy remain in charge of facts. Research tasks never
publish themselves. This queue is durable in Git and can be resumed by a later local Codex run without this chat.

The weekly `nations-refresh` workflow checks already cited sources and opens a pull request. It does not discover
missing governments or peoples. Its presence in the checkout does not prove its schedule or repository permissions
are currently enabled. The architecture's proposed `nations_author.py` is not present in the current tools.

## Files

- `us_federal_directory.json`: every name record in the January 2026 federal notice, with its entity type,
  source, date, historical aliases and unreviewed profile crosswalk. This is directory information, separate from
  the mixed people/government profiles. The captured canonical registry audit measures 457 researched profiles, separate from the 577 federal source-name records. Directory-only names can be shown with their source and a clear
  profile-pending label. New facts still pass the existing review lane.
- `coverage_queue.json`: tasks, priorities, leases, source scopes, dated receipts and independent-review states.
- `ca_registry_groups_2024.json`: dated Canadian administrative-name snapshot, with 634 named registry groups
  from the 2024 report. It is not a complete list of Canadian Indigenous peoples or a current government count.
- `directory_sources.json`: research sources, exact host allowlists and their distinct entity units. This does
  not modify `../source_priority.json` or approve a source's claims for publication.
- `initial_audit.json`: measured initial registry and directory counts. Counts are tied to the registry hash.
- `receipts/`: retrieval records and public-source snapshots. The existing `.vercelignore` excludes `data/`
  from the website. These are internal site records, not secrets; the GitHub repository is public.

## Count discipline

The [2026 federal notice](https://www.govinfo.gov/content/pkg/FR-2026-01-30/html/2026-01899.htm) states 575 Tribal
entities. Its structured name list contains 577 distinct records: 348 in the contiguous-state section and 229
in Alaska. All records are preserved and the difference is explicitly unresolved. The
[BIA directory](https://www.bia.gov/service/tribal-leaders-directory) dataset fetched for this audit has 602
rows: 577 classified Tribe and 25 classified Affiliate. These are measured directory rows, not a new legal
recognition finding, and the GIS data cannot establish land ownership.

The captured registry has 143 US-associated entries, including governments and broader peoples. There are
45 exact name/alias candidate rows in the federal-directory crosswalk and 532 without such a candidate.
Those initial candidate matches were unreviewed in that captured audit. Four government crosswalks were subsequently reviewed with AI assistance and linked by explicit receipts. Neither 143 nor 45 is a count of confirmed federal-government profiles,
and 532 is not a proven count of absent nations. No government-coverage percentage is calculated.

Canada's [First Nation Profiles](https://services.sac-isc.gc.ca/fnp/main/Index.aspx?lasng=eng) states 619 First
Nations. Its [2024 Indian Register report](https://www.sac-isc.gc.ca/eng/1753213597358/1753213649039) distinguishes
619 bands from 634 registry groups. Inuit regions, Inuit communities, Metis governments and broad peoples need
separate source inventories. A four-region Inuit map is not a four-community denominator.
The saved Canadian report contains 646 numbered headings. Excluding its 12 explicitly labeled General list
administrative headings leaves 634 named groups. The snapshot preserves those group names and codes,
dated to 31 December 2024, with all identity crosswalks unreviewed.

Other recorded units include [Peru's 55 identified peoples](https://bdpi.cultura.gob.pe/mapa-de-pueblos-indigenas-u-originarios),
[Brazil's 391 census ethnicities/peoples/groups](https://www.ibge.gov.br/brasil-indigena/),
[Colombia's 115 census peoples](https://www.dane.gov.co/files/investigaciones/boletines/grupos-etnicos/infograf%C3%ADa-grupos-etnicos-2019.pdf)
and [Guatemala ALMG's 22 Maya linguistic communities](https://almg.org.gt/actividades-2/). Their source dates and units
stay attached. Community, language, territory, governing body, census category and broader people are never
silently equated. A language list is not an all-Indigenous-peoples directory. State recognition does not decide
who may identify as Indigenous, and source lists are not claimed to enumerate the entire world.

## Priority and recurring work

Chiricahua identity and present-day governing bodies come first, including the Fort Sill government's own
account and the Mexican catalogue. Keep Fort Sill government identity, Mescalero government identity and the
broader Chiricahua people distinct until sources and naming review settle their relationships.

The three Ute governments each have their own task. The Nuche entry now remains a broader Ute people record, with the three government names removed from its aliases.
Separate Southern Ute, Ute Mountain Ute and Ute Indian Tribe profiles were added on 12 October 2026.
Do not duplicate them. Preserve the broader people record and review identity crosswalks against the original sources.

After owner priorities, enumerate Americas sources and rotate global geographic lanes at equal priority.
Read at most three subjects per run. Daily execution belongs to the Codex heartbeat, which the primary session
manages. This tooling installs no local model, service, scheduler or background executable.

From the repository root:

```text
python tools/nations_research.py validate
python tools/nations_research.py audit
python tools/nations_research.py reconcile --write
python tools/nations_research.py next --limit 3
python tools/nations_research.py claim --task TASK_ID --write
python tools/nations_research.py finish --task TASK_ID --note "Factual handoff" --receipt RECEIPT_JSON --write
python tools/nations_research.py block --task TASK_ID --note "Measured source failure" --write
```

Audit, validation and planning are read-only. Reconciliation prevents re-adding explicitly linked existing
profiles, and separates unreviewed candidate identity work from new-profile drafting. It does not invent
an identity match or a human review. Endonyms and short names without exact matches still need a source-backed
identity check against names, aliases and the nation's canonical site before a new profile is drafted.
A claim creates a four-hour lease; a later run can reclaim an expired
lease. A successful handoff goes to `needs_review`, never to approved or published. A blocked source has a one-day
retry delay. One writing steward at a time owns the queue; Git conflict review is required after concurrent edits.

Each source read needs its real retrieval date. HTTP reads record the actual status and saved-body SHA256.
Browser-tool receipts record the observed title and supporting text and omit unknown HTTP status. Failed fetches
remain failures; no inaccessible source becomes verified through a guessed receipt. New source hosts need review.
Plain HTTP links from the BIA dataset remain disabled until a separate HTTPS and source review is recorded.

Research land rights, water, governance and current risks from the nation's own statements first, followed by
official institutions and the established source priorities. Risk starts `unassessed`. A risk signal must retain
its source URL, publication date, event date and receipt, and stays pending independent review. Historical events
do not become current emergencies merely because the page was fetched today. No inferred urgency score,
unsourced casualty number, sacred or restricted cultural detail, private personal record, or outreach belongs here.

Every profile draft should include an explicit identity unit, source-backed preferred name, evidence phrases,
and an independent verification/respect handoff through the existing regional research files. Ordinary source
and identity review may be agent-led and labeled AI-assisted where existing policy allows. Reviewed pull
requests and the owner's standing publication authorization control release; this queue adds no blanket
human-approval barrier. Actual human-only restoration rules, overrides, corrections and nation-led takedowns
still apply. Do not use the queue to bypass those rules or publish unreviewed AI claims.

## Verification

The accompanying stdlib tests cover mixed-unit counts, unresolved source-count discrepancies, unreviewed links,
HTTPS/host boundaries, bounded regional selection, expired leases, review handoffs, retry backoff, and read-only
defaults. Test fixtures are fictional and never enter the published data.

```text
python -m unittest discover -s tools/tests -p test_nations_research.py
```

If a restricted Windows sandbox cannot write its temporary directory, set `ZOTHEOS_TEST_TMP` to an explicitly
owned scratch directory. Tests never alter the published registry.

## Source inventories added in the October 12 steward cycle

`ca_fn_profiles_2026.json` preserves 638 distinct First Nation Profile search records observed on
October 12, 2026. A fresh landing page still states 619; the 19-record difference remains unresolved.
The observation date is not an effective date for every record. These records are separate from the
634 administrative register groups dated December 31, 2024. Four literal question-mark source labels
remain visible and prioritized for review against the communities' own names. No inferred correction
or cross-catalogue identity match was approved.

`br_census_groups_2022.json` preserves 391 named leaf census categories. The source table has 404 data
rows: 12 subtotal headings and one unspecified residual response are excluded. Eight named leaf
categories under the other-Americas heading remain included. Source indicators are statistical IDs,
not government identifiers. Asterisks remain in the original source labels and their meanings are
explained publicly, including linguistic-family responses and self-declared names historically
classified as having disappeared. The saved table is a 2022 census snapshot; a revised 2026 edition
was not established. The original shorter fetch pacing is recorded as a policy defect, and both
primary sources were reread with compliant pacing and identical body hashes.

The two inventories create 1,029 pending per-record research tasks, not 1,029 new nation facts or
government profiles. Exact-name candidates create separate identity-review tasks. The offline queue
can validate and reconcile these typed IDs and still selects at most three subjects per run. A name
that happens to match an existing broader people is not automatically the same government or census
category. Preferred names, identity relationships and own-source histories remain research work.

`sources/chiricahua-scope-2026-10-12.context.json` and the resources page provide a bounded source guide.
Fort Sill, Mescalero and Chiricahua Apache Nation remain separate canonical records. INPI's N'dee
account is broader than Chiricahua and does not establish a single government or an inventory of
named Mexican communities. That unresolved work remains in a separate priority task.

`publication_holds.json` can suppress a directory-only ID using a dated removal receipt. It does not
replace canonical profile/fact overrides, approve restorations or create a removal request. It starts
empty. Holds apply to all name inventories and their font input; no directory-only name is restored
automatically. Composite named resource cards bind to canonical nation IDs and disappear when any
referenced profile is held. Update an existing context item when only its review date changes;
do not append duplicate cards in a new daily file.

The batch record is `batches/2026-10-12-140316.json`. Full source captures stay in local research
artifacts; public repository receipts exclude session headers and form state. Missing HTTP access
remains a failure, not evidence. No new human verification, urgent risk signal, recognition finding
or complete-coverage claim was created.


## Inclusive US coverage, October 14 UTC observation cycle

The owner's priority is all Indigenous peoples and distinct Nations in the US, including communities outside
federal and state recognition. This is a continuing research goal, never a completed-coverage claim. The new
`us_coverage_plan.json` tracks all 50 state source-discovery scopes and four additional lanes: communities
outside recognition lists, Native Hawaiian peoples and communities, Alaska villages/peoples/organizations,
and cross-border or wider US-associated communities. Virginia and North Carolina source inventories are
preserved; 48 other state discovery scopes remain pending. Those scopes are work units, not Nation totals.
A state directory can be preserved while its unlisted communities and histories remain incomplete.

`us_va_state_directory_2026.json` contains 11 observed table rows. Seven source asterisks mean the Virginia
page marks both federal and state recognition; this is attributed notation, not a new legal-status finding.
`us_nc_state_directory_2026.json` contains nine observed tribe headings. NC DOA directory wording says Catawba
petitioned for recognition, while its landing page announces recognition at a June 6 meeting without an
established year. The discrepancy remains visible and queued; nine headings are not a certified recognition
total. Both inventories use `state_tribal_directory_listing`, `snapshot_kind: source_observation`, and the
UTC retrieval day, not an inferred legal effective date. Overlapping lists never create additional Nations.

Every source/own-site link receipt must exist, stay within the bounded receipts directory and match its
measured URL, hash and timestamp. Four Virginia own-site identities and one Lumbee own-site identity were
read and independently reviewed with AI assistance. Canonical identity crosswalks remain unreviewed. No
new historical fact, human receipt, urgency claim or recognition adjudication was created. Full captures
remain local; repository receipts omit cookies, sessions and form state and say where capture bytes live.

Named source notes use `scoped_notes` with explicit directory IDs. Holding any bound record suppresses the
whole note; a named discrepancy's supporting link follows its subject's hold. This prevents an otherwise
removed directory name from surviving in a note. Removing a required inclusion lane or the whole plan when
state inventories exist fails the build. The public directory preserves every original name in its HTML;
JavaScript adds source selection, 40-record browsing and searchable names. No-JavaScript readers retain
inventory anchors and browser Find. Source counts, observation dates and profile checks retain their own
meaning. The footer's compilation/check line is explicitly scoped to researched profiles.

The persistent queue contains per-record identity/history tasks, state-level source discovery and explicit
inclusion-gap tasks. Researchers must locate and read own and primary sources before adding facts; discovery
tasks without approved source IDs must establish a reviewed host allowlist before their first captured read.
Do not turn a state label into a homeland boundary, government count or requirement for Indigenous identity.


## October 15 source followup

Approved NC commission minutes, visually read because the PDF is scanned, record the Catawba recognition motion
in June 2026. The minutes are headed June 5, while the DOA announcement says June 6 without giving its year.
The old directory still describes a petition. The public note now distinguishes the supported month from the
unresolved day difference; it does not assign a legal effective day or alter the October 14 directory snapshot.
April committee-report acceptance and September minutes approval are not new recognition events. Supporting
source links are bounded, match successful measured receipts and follow the discrepancy subject's hold.

INPI's linked KML contains one N'dee/N'nee/Ndé record of type Sede in Chihuahua. The existing source guide adds
that distinction without copying coordinates, creating a government identity or claiming all communities.
A located own-published candidate site denies automated reading; no content was fetched or verified. INALI
failures and the inaccessible legislative summary remain failures, not evidence for public facts. Original
canonical facts, identity crosswalks, human receipts and old source observation dates remain unchanged.

The two source tasks move to needs_review with real receipts. Separate pending followups retain the unresolved
day discrepancy and need for permissible own-government sources, with a seven-day retry delay to avoid routine
repeated reporting of unchanged material. Source guides are AI-assisted and do not claim human approval.


## October 15 Alabama source expansion

`us_al_state_directory_2026.json` preserves nine name headings from the commission's publicly linked roster.
The commission page states nine listings with one federal overlap. These are source records, not nine new
Nations or complete Alabama coverage. The source has one physical PDF page with a printed PAGE 2 footer;
no publication or recognition effective date is inferred from its upload path or Last-Modified header.
Original source capitalization and abbreviations remain visible. No leaders, personal contacts or imagery
were imported. All identity crosswalks remain unreviewed, with nine typed own-source/history followups.

The inclusion plan now preserves three state source inventories and leaves 47 state discovery scopes plus
all four additional inclusion lanes pending. State recognition never defines who is Indigenous. Name search
now precedes the long inclusion and source chooser sections while preserving no-JavaScript name access.
Alabama rows support the same receipt, scope and takedown controls as Virginia and North Carolina. The named
asterisk explanation is bound to its subject; a hold removes that note with the source row.

A candidate own-source redirect was recorded for Poarch. Genuine robots404 was treated as unavailable under
the existing verifier policy and RFC 9309 section 2.3.1.3; the later canonical robots200 allowed public paths.
The canonical homepage returned HTTP403. Reading stopped immediately. No denial was bypassed, no own
identity/history claim or official website link was published, and its followup is deferred for seven days.
Failed and unknown access states remain distinct from successful source receipts. Full source captures stay
local; only sanitized provenance metadata enters this public repository.


## October 15 afternoon source and history batch

`us_nj_state_directory_2026.json` preserves three exact labels from the New Jersey commission's representation
paragraph. They are named representation groups, not a complete recognition register. Inter-Tribal People is
a separate membership category, not a fourth Nation. Nine commission members, four representation categories
and three named groups are different units. The scope is explicitly shown in the source inventory chooser.
No preferred-name, canonical identity or current legal recognition determination is inferred. Sand Hill and
Cohanzick source leads stay in an explicit beyond-commission discovery task, not silent aliases or approved
government identities. Historical 2018 and 2019 announcements and conflicting creation-law labels remain
research evidence; no current recognition event or emergency is invented from today's observation date.

Four state source inventories are now preserved, with 46 state discovery scopes and all four additional
inclusion lanes pending. Source records still overlap and are never added as a count of distinct Nations.
State namespace validation and directory removals now derive from explicitly configured typed inventories,
so adding a state cannot leave its source labels or takedown namespace out of sync. Unknown states remain
rejected until their inventory contract is configured.

The Ute Mountain Ute profile adds one own-source historical homelands paragraph and direct source link.
The Tribe's account describes parts of four present-day states and shared historical border areas. It is not
a present-day reservation map, property ruling or jurisdiction determination. The October 15 fetch matched
the October 12 homepage bytes; this is a fresh review of an unchanged source, not newly published history.
Distinct Ute governments and the broader peoples overview remain separate. No sacred material or coordinates
were imported, and no existing fact was newly verified by adding this contextual account.

Context review dates now validate against the actual UTC calendar day, independently of the canonical model's
last fact-check day. New source review never requires backdating evidence or advancing unrelated checked,
last_verified or generated values. Actual future or invalid context dates, wrong nation/URL links, removed
nations and held fact references still fail or suppress publication under the existing bounded contract.


## October 15 own-source histories and mobile directory

The Southern Ute and Ute Indian Tribe profiles gain five short historical context layers and four direct
own-publisher resources. These stay separate from canonical fact checks. Southern Ute layers cover the
Mouache and Caputa homelands, allotment, restoration and education. The Ute Indian Tribe layers attribute
its Uncompahgre land-restoration account and a dated July 2025 water-case statement. A reported court
recommendation is not a final judgment or a current case outcome. Unknown PDF publication dates and
hearing years remain unknown. No acreage, present jurisdiction, urgency score or private/sacred detail
was imported. The two governments and Ute Mountain Ute remain distinct.

Context notes may carry an optional title of at most 160 characters. Invalid, blank and oversized titles
fail validation. Titles are escaped HTML headings and follow the same publication/removal controls as
their paragraphs. Untitled legacy output stays identical. Source review dates never advance unrelated
canonical checked, last_verified or generated dates.

The Nanticoke Lenni-Lenape source followup captured a self-branded current-site candidate and an NJ Education
document with older published links. The older published host's robots returned HTTP500. Reading stopped
without a homepage request or alternate-host bypass. Current ownership linkage remains pending: the
directory official_url stays null, its canonical crosswalk stays unreviewed, and the draft history stays
unpublished. The queue records the actual failure and a one-day retry backoff. Self-branding alone did not
become a verified ownership chain. No directory names were removed because a source could not be checked.

The directory now places name search immediately after its introduction, before the optional source
filter. The complete profile/source distinction remains in a default-closed native details element.
Every existing static source record, ID, script, stylesheet and source disclosure is preserved. Search
still works in bounded batches and all names remain in HTML without JavaScript. Current coverage remains
2,272 differently scoped source records in eight lists, 457 canonical profiles, four preserved state
source inventories, 46 other state discovery scopes pending, and four additional inclusion lanes pending.
These numbers do not count distinct Nations or establish complete US or worldwide coverage.


## October 15 next own-source histories and reading design

Three existing profiles gain nine short, titled layers: Ute Mountain Ute, Fort Sill Apache and Catawba.
Seven own-publisher resource links are new. The existing Ute Mountain Ute Natural Resources and Fort Sill
history resources are updated in place, with exact successful receipts and their own October 15 review
dates. No new canonical profile, directory identity match or canonical fact refresh is claimed.

Ute Mountain Ute rights dates remain attributed to its Natural Resources account, rather than an
independent interpretation of the underlying Act or consent decree. Environmental and educational
pages describe program purposes and reported curriculum collaboration, not measured outcomes, current
operation or confirmed completion. Fort Sill context explains coercion around displacement and later
institutional rebuilding. The source's mid-1970s period is retained; no exact 1976 date is invented.
Preservation goals are distinct from proof of current classes or outcomes. Related Apache and Ute
governments and broader peoples remain separate records.

Catawba context covers land pressure, constitutional organizing and land/community planning. Its own
About page gives conflicting 1951 and 1959 federal-status-removal years. Neither year is adopted, the
resource explains the conflict and a separate dated followup remains pending. The existing North
Carolina exact-day discrepancy and retry delay are unchanged. The Black Snake Farm resource labels its
July 15, 2025 FAQ and funding stated through June 2026; current funding, eligibility, schedules and
availability are not established. No aid availability or present legal outcome is promised.

Thirteen sanitized HTTP receipts preserve eleven successful responses and two genuine robots404
responses. Missing robots files are absence of published restrictions under the existing unavailable-
robots policy, not positive permission or endorsement. Actual body hashes, timestamps and paced reads
are retained; no denied source, outside host, sacred detail, personal contact or coordinates were used.
Full source bodies remain local audit artifacts. Reviews are AI-assisted, not human or Nation approval.

Context reading styles now separate subsection headings, paragraphs and source-review dates; resource
links offer at least 44px height. The shared stylesheet is content-addressed, so the build updates its
reference across generated Nations pages. Theme tokens, motion code, the landing page, game, owner-
supplied intro and canonical data remain unchanged. Browser phone/tablet/desktop checks and their
limits are recorded separately; no physical-device or screen-reader certification is claimed.

The queue and source catalogue retain this bounded batch and the unresolved year conflict. Coverage
still consists of differently scoped source records, not a complete list of distinct Nations. Four
state source inventories remain preserved, 46 other state discovery scopes and all four additional
inclusion lanes remain pending. The batch record is batches/2026-10-15-us-next-histories.json.


## October 15 missing Virginia profiles and directory access

Two previously directory-only communities now have separately researched profiles: Cheroenhaka
(Nottoway) Indian Tribe and Nottoway Indian Tribe of Virginia. Their own published names, official
sites and distinct identities were independently AI-reviewed before the two Virginia source rows
were linked. Shared Nottoway wording does not merge governments or establish exclusive representation.
Empty aliases preserve that distinction.

Seven short facts and four titled historical layers use the Tribes' own pages. Topics include
community continuity through land loss and reclassification, 2002 Cheroenhaka government reorganization,
historical language records, the public 1821 petition account and the Nottoway center's May 5, 2012
opening. Four direct resources let readers continue at the publishers. Source publication dates remain
unknown except the Cheroenhaka snapshot's printed December 31, 2022 update. Historical dates do not
establish current recognition, jurisdiction, visitor access, fluency, funding or measured outcomes.
Intertribal allegations and derogatory colonial classifications are not adopted.

The existing assembler compiled only the new reviewed input in isolation. The existing HTTP verifier
then actually checked all seven new evidence phrases across six cited URLs, with robots rules and
a 10.2-second host interval. Its legacy compile date was replaced with the real candidate assembly
day. The final selective import preserves every prior canonical nation/fact object and its clocks.
Raw, verification and respect records remain durable inputs; no human or Nation approval is claimed.

Mattaponi robots and homepage returned HTTP200, but the homepage footer requires expressed written
Tribal Council permission to reuse content. No Mattaponi history or empty profile was published.
Its existing directory label and verified own-site link remain visible. A dated reuse-scope followup
retains that distinction, with a seven-day not-before date and no routine re-fetch of the unchanged
notice. This is not an access failure, received takedown, blanket removal or legal ruling.

The optional Profiles Ready To Read checkbox combines with name search and source inventory. It
filters only reviewed directory links to actually public profiles. Six linked source records do
not mean only six researched profiles exist: the hint links to all profiles. Pending source records
remain available when the filter is off, and all names remain in static HTML without JavaScript.
The direct Browse Matching Names link avoids unnecessary scrolling past the source explanations.
Native checkbox/keyboard behavior, bounded paging and explicit-source/deep-row resets remain checked.

Current measured coverage is 459 canonical profiles, 1,294 raw facts, 1,292 public facts and two held
facts. The directory still has 2,272 differently scoped source records in eight lists. Four state
inventories are preserved; 46 other state discovery scopes and four inclusion lanes remain pending.
These overlapping units are not a count of distinct Nations or complete US/worldwide coverage.
The canonical game-card export includes the same two new profiles without changing game mechanics.
The batch and independent reviews are recorded in batches/2026-10-15-us-missing-virginia.*.json.

## October 16: Two Missing US Profiles And Clearer Results

Nansemond Indian Nation and Upper Mattaponi Tribe now have distinct own-source profiles with eight
checked facts, four history layers and four resources. Separate identity reviews link two Virginia
and two federal source records to these same two profiles. Each source record keeps its original
category and date; no recognition list defines Indigenous identity.

Patawomeck public access succeeded. New own-content-based history remains pending a conservative
reuse-scope review, while its existing directory name and verified own-site link stay visible. This
is not a takedown, access denial, removal request or legal ruling about facts. The separate Mattaponi
publisher-condition followup remains unchanged. Source checks use October 16 UTC; historical dates,
page metadata and old fact clocks retain their own meanings.

Current coverage comprises 461 canonical profiles, 1,302 raw facts, 1,300 public facts and two held
facts. The directory retains 2,272 mixed-scope records in eight inventories, with ten reviewed profile
links. Four state inventories are preserved; 46 state discovery scopes and four additional inclusion
lanes remain pending. The persistent queue contains 1,812 tasks. These are different units, and none
supports a complete US or worldwide coverage claim.

Matching Names gains an adjacent summary and useful empty-result recovery. The single original live
status, native links, retained filters, bounded paging and no-JavaScript names remain part of the
reading contract. Source and control review do not replace final browser and deployment verification.


## October 16: Exact Sources For History Layers And Two Open Research Gaps

Coharie's two existing context layers now carry explicit native source links: the schooling layer
points to the Tribe's history page, and the river layer to its Great Coharie River Initiative page.
Their text, original review dates and canonical facts remain unchanged. Optional `source_urls` accepts
one to four distinct exact URLs already described by the same Nation's approved official resources.
References resolve across context files without depending on filename order. Unapproved, malformed,
cross-Nation, control-character or ambiguous references fail validation. If a referenced resource is
held, its associated layer and citation remain hidden. Older notes without explicit references are
not backfilled or rewritten. Citation and context review dates keep their separate meanings.

Meherrin and Occaneechi missing-profile research reached successful public responses, then stopped
at different publication-scope concerns. Meherrin's stated site-use conditions need scoped review;
no written Tribal authorization is claimed. An Occaneechi history capture contains unrelated
material, and its dated media disclaimer also needs scope review. No actor, blanket site-compromise
claim, legal restriction on facts, recognition finding or current emergency is inferred.

Both tasks remain `needs_review` with explicit pending publication scopes, no routine refetch,
no automatic restoration and no outreach. Their directory names and original October 14 source
edition stay visible. No new profile, historical facts or community endorsement is published from
these sources. These are not received takedowns or failed-access receipts. The existing directory
removal-hold mechanism, prior publisher conditions and fact/person restoration controls are unchanged.

Coverage remains 467 canonical profiles, 1,326 raw facts and 1,324 public facts, with two held facts.
The directory retains 2,272 overlapping source records. The 1,812-task queue has 1,682 pending,
128 needing review and two existing blocked tasks. Different source units are not added into a count
of distinct Nations, and no complete US or worldwide coverage is claimed. The batch and source
metadata are retained in `batches/2026-10-16-us-source-scopes-and-layer-links.json` and `receipts/`.

## October 16: Sappony, Waccamaw Siouan And Native History Navigation

Two missing North Carolina directory profiles gain separately reviewed own-source histories. Sappony
preserves its High Plains community across North Carolina and Virginia, changing livelihoods, chosen
name and shared family governance. Waccamaw Siouan preserves an attributed account of refuge and
continuity, the completed 1986 to 2005 leadership period of Priscilla Freeman Jacobs, member governance
and stated educational aims. Related peoples and similarly named governments remain distinct.

Eight facts passed the actual isolated verifier across six cited URLs with robots enabled and a
10.2-second host interval. Seven own resources support four short reading layers. Unknown publication
dates stay unknown; historical event dates and actual October 16 checks remain separate. Older statewide
counts, uncertain early-contact chronology, oral-origin accounts, personal contacts, media and current
service promises are excluded. The Sappony community HTTP 404 and inspected-but-unused article are recorded
as limits, not successful sources or a profile-wide takedown.

Optional per-note reading_id creates stable native heading targets. With at least two visible opted-in
layers, In This History offers wrapping touch/keyboard links. Duplicate IDs within one Nation fail even
if a candidate is held. Holds suppress the related link and target; surviving IDs never renumber.
Legacy fragments without opt-in remain byte-exact. No new scripts, storage or remote request is added.

Coverage is 469 canonical profiles, 1,334 raw facts and 1,332 public facts, with two prior held facts.
The 1,812-task queue changes only these two subjects; 1,680 tasks remain pending, 130 need review and
two prior tasks remain blocked. Directory names still comprise 2,272 overlapping records, not distinct
Nations. Meherrin, Occaneechi and all prior publication-scope/backoff decisions remain unchanged.
The source batch is batches/2026-10-16-us-sappony-waccamaw.json. Review and live verification are separate
release gates; no human or Nation approval is claimed.

## October 16: MOWA And Practical Pathways

The three-subject batch preserves MOWA as distinct from other Choctaw peoples and governments. Its
own historical accounts support four checked facts, two titled reading layers and four own links.
No recognition adjudication, current membership, service outcome, restricted knowledge or media is
imported. Exact response hashes are metadata; full publisher bodies stay outside the repository.
Four new facts passed the actual isolated verifier with robots enabled and a measured 10.316439-second
minimum interval in the final run. The earlier measured 10.195433-second gap is recorded, not rounded
into compliance. The bounded repeat used a 10.3-second wrapper floor; both attempts remain in evidence.

Piqua remains needs_review for an express name/seal-use condition, manual-only with no automatic
refetch/restoration or alternate-source bypass. Echota remains blocked after a pre-HTTP TLS hostname
failure, with one-day backoff and no invented HTTP response or source hash. Existing directory labels
and the original Alabama source date remain visible. The other 1,809 queue tasks stay unchanged.

The ten practical pathways use source-linked context plus explicitly attributed ZOTHEOS planning
proposals. Public offices do not replace a Nation's sovereignty. UNDRIP, country-specific law and
community protocols are distinct. US ICWA eligibility is not universal. OCAP is scoped to First Nations
in Canada, with FNIGC's trademark attribution. No translation invention or unauthorized voice reuse
is proposed. Optional named canonical examples inherit all fact/Nation holds, receipt clocks and
person/grace labels. A held named source removes the entire dependent chapter and offline brief entry.
There are no new guide scripts, forms, uploads, browser storage or network providers.

Source records: batches/2026-10-16-mowa-and-pathways.json and
batches/2026-10-16-practical-pathways-sources.json. Release checks and live verification remain separate.

## October 16: Own Sources And Reader-Controlled Practice

A bounded three-subject batch adds distinct UCAN and Southeastern Mvskoke profiles using their own
published sources. Two separate source authors cross-reviewed the proposals. Eight facts passed
actual isolated verification with robots enabled and no redirects. Exact response hashes and source
dates remain distinct; original bodies stay outside the repository. No human or Nation approval is implied.
Ma-Chis returned HTTP403 at robots; the directory remains and a one-day backoff is recorded.

Four Paths To Action examples connect canonical source facts with clearly hypothetical planning
exercises. Public evidence precedes questions, numbered steps, limits and reflection. No outreach,
submission, land access, fundraising permission, legal entitlement or current-service outcome is promised.
The new examples inherit canonical holds, receipt clocks and person/grace labels. There are no new
guide scripts, forms, browser storage or network providers. The blank action brief remains available.

Source record: batches/2026-10-16-own-sources-and-practice.json. Publication and live checks remain separate.

## October 16: Community Histories And Focused Pathway Briefs

A bounded three-subject batch adds distinct Cherokee Tribe of Northeast Alabama and Absentee
Shawnee Tribe of Indians of Oklahoma profiles using their own published sources. Separate automated
reviews checked source meaning and respect conditions. Eight facts passed actual isolated source
verification: seven fact URLs and two robots files, with measured post-response spacing above 10.6
seconds, no redirects or retries. Metadata dates, historical dates and actual check dates stay separate.
No human or Nation approval is implied. Agua Caliente's robots returned HTTP403; its directory row
remains, with one-day backoff and no content fetch or alternate-host attempt. Other tasks stay unchanged.

Two new hypothetical examples support private role maps and community-led learning plans. Neither
creates legal routes, citizenship rights, teaching authority or cultural reuse permission. Ten chapter
briefs add native downloads, blank offline reader fields and selected sources without new scripts,
forms, storage or network providers. Required-source holds remove dependent briefs from the normal
build; named-example holds do not hide unrelated chapters. Shared blank-brief access remains.

Source record: batches/2026-10-16-community-history-and-pathways.json. Publication and live checks remain separate.

## October 16 Local Steward Cycle: Continuity And Accountability

Two missing governments, Kaw Nation and Otoe-Missouria Tribe, gain own-source profiles with four
historical layers and eight resources. A third scoped subject, Yurok Tribe, gains a durable-release
fact, context and resource feeding a hypothetical commitment-ledger example. Existing profile and
fact clocks stay unchanged; only the nine new facts pass isolated actual verification. The ten HTTP
responses contain seven fact sources and three robots files. Reads use actual UTC dates: author
access on October16 and new fact verification on October17. Source phrases alone do not establish
meaning, permission, current legal effects, opening outcomes or Nation approval; separate pinned
automated source and respect reviews remain recorded. The held source lanes stay unchanged.

Only the two selected federal profile tasks changed; other tasks and source inventory editions are
preserved. The directory still does not define Indigenous identity or complete coverage. A food-project
practice draft remains outside this release pending its separate review. Chapter-local native links
make preparation and sources easier to reach without collapsing reading or adding browser code.
Source record: batches/2026-10-16-continuity-and-accountability.json. Publication/live checks are separate.

## October 17: Ponca Institutions And Source Boundaries

One missing government profile, Ponca Tribe of Indians of Oklahoma, gains four own-source facts,
two contextual reading layers and three resource links. The distinct Nebraska Ponca record remains
unchanged. Modern institutional dates are separated from the people's origins. Earlier homeland
and displacement history remains visibly incomplete; robots-disallowed paths were not fetched.

Six author reads and three fresh isolated verifier responses carry actual October 17 UTC timestamps
and hashes. Independent automated source-meaning, identity and respect review is pinned separately;
there is no human review or Nation endorsement claim. All 476 prior canonical objects, clocks, holds,
overrides and all existing Paths examples remain unchanged.

Wichita's selected own-host robots request returned actual 403 before any content page. No retry,
redirect, alternate host or bypass followed. Its task is blocked with a dated receipt and canonical
backoff. Only these two queue tasks changed. The directory preserves source editions and the other
rows. Coverage remains incomplete. Source record: batches/2026-10-17-ponca-and-source-boundaries.json.
Publication and live checks remain separate from research review.

## October 19 UTC: Southern Nations And Living Continuity

Two missing governments, Caddo Nation of Oklahoma and Alabama-Coushatta Tribe of Texas, gain
own-source profiles with eight facts, four layered histories and six direct resources. Separate
automated cross-reviews check meaning, identity, rights and source budgets. Unchanged isolated
compiler/validator and actual bounded verification check only the new facts. Twelve author
reads and seven verifier responses carry actual UTC times and hashes. Public receipts omit
publisher bodies, raw headers/cookies and local capture paths; no human or Nation approval is claimed.

Caddo removal experiences remain distinct; language archives are subject to the Nation's access
conditions. Alabama-Coushatta migration dating remains unresolved rather than guessed. Its 1987
restoration is a dated legal-status milestone, not a people's origin. Tribal service listings do
not establish current eligibility or outcomes. The two governments do not stand for all related
peoples or communities. Source editions, earlier holds, overrides, clocks and all other queue tasks
remain unchanged; existing access/reuse blocks are not retried. Fact-bound new context layers and
resource links inherit later canonical holds; the separately reviewed Alabama services directory
has no matching canonical fact and remains subject to explicit resource/Nation removal rather
than a general URL-wide hold. Required publication and live checks remain separate.

Source record: batches/2026-10-19-southern-nations-and-continuity.json. Coverage remains incomplete.

Minimum recorded verifier spacing was 10.594455 seconds, meeting the published three-second
source policy and the captured robots rules but falling 0.005545 seconds below the wrapper's
extra 10.6-second target. Monotonic elapsed deltas were not captured, so the clock cause remains
unknown. The exact receipts and qualified independent audit are retained; the result is not
rounded into compliance and no unnecessary repeat fetch is made. Future wrappers should add
padding and record monotonic deltas alongside UTC timestamps.

## October 25 UTC: Eklutna Continuity And Land Rights

One previously directory-only Tribal government gains four own-source facts, two history layers
and three resources. Its own published name leads, the directory name remains an alias, and
broader Dena’ina identity is not equated with one government. The office’s 1961 milestone is not
an origin or recognition date; river work is not called completed restoration. Separate author
and source-meaning/respect review, followed by the unchanged isolated compiler and fresh verifier,
retain actual October 25 source dates. Public metadata omits bodies, cookies, headers and local
paths. Sleep target 10.8s produced a minimum recorded monotonic gap 10.796s, above the conservative
10.7s and published 3s thresholds; actual values remain explicit, cause unknown, without rounding.
Only one queue task and one directory crosswalk change. Other records, holds and source clocks
remain. The existing Living Gallery and printable brief work are preserved. No person or Nation
approval is claimed. Source record: batches/2026-10-25-eklutna-continuity.json. Coverage incomplete.

## October 27 UTC: Depth, Source Gaps And Native Resource Navigation

One new Louisiana government profile adds four own-source facts, two history layers and three
resources. Separate author and source-meaning/respect review retain institutional dates within
longer continuity and distinguish the Louisiana and Texas governments. Six actual author reads
and four fresh verifier responses passed; minimum verifier gap is recorded without rounding.

Two other subjects remain blocked for further research. Ak-Chin has captured 200/200/301 responses
and unrelated homepage link labels, without an inferred cause or facts. A related Indigenous
publisher visibly links a Ramapough candidate host; the subject DNS attempt returned no HTTP
response. Its identity and use restrictions remain unverified. Original restricted-environment
DNS failures remain separate from actual source attempts. Public metadata excludes bodies,
cookies, raw headers, private contacts and local paths; no person or Nation approval is claimed.

Only three queue tasks and one reviewed directory crosswalk change; other records and editions
remain. Existing holds and source clocks are preserved. Independent preimplementation acceptance
tests protect the new native Publisher Resources jump, hidden-source suppression and unchanged
legacy markup. Full prose remains open with no new script, tracker or print behavior.
Source record: batches/2026-10-27-depth-sources-and-navigation.json. Coverage remains incomplete.

## October 27 UTC, Second Batch: Three Source-Discovery Gaps

This bounded batch attempted six exact-host reads for three directory-only subjects. Five HTTP
responses were received and one HTTPS attempt stopped at certificate validation before HTTP.
Alabama-Quassarte needs a secure permissible source; no certificate validation was bypassed.
The Alturas BIA lead points to a California Tribal Families Coalition directory entry, whose
captured links did not establish a Nation-owned website. That is not proof that no website exists.
Apache Tribe of Oklahoma's candidate homepage included unrelated excerpt wording; its cause is
unknown. Source integrity and rights require further review before facts or official links.

No profiles, facts, histories, identity matches or official links are added. All 481 canonical
profiles, 1,383 raw facts, prior fact clocks and existing holds remain exact. The 2,272 overlapping
directory source records retain their names, dates and identity review states. Coverage remains
incomplete worldwide. Three queue tasks receive explicit gaps and the normal one-day backoff;
1,809 other tasks are unchanged. Queue totals: 143 needs_review, 11 blocked and 1,658 pending.

Measured response hashes, actual October 27 UTC check times and sanitized metadata are recorded
in research/batches/2026-10-27-1400-source-discovery-gaps.json. Full captures stay local. A pre-HTTP
failure has null response status, final URL, body length and body hash; its empty local capture
is separately identified. No publisher outage, compromise, legal ruling or emergency is inferred.
No human review, permission or Nation endorsement is claimed. Existing mobile/desktop reading
navigation, Living Gallery, Paths To Action and Theater output are preserved.


## October 29 own-source histories

Two distinct government profiles, Augustine and Bad River, join the existing Fort Peck profile
through a bounded three-subject review. Fort Peck is deepened, not duplicated. Ten new facts,
six reading layers and eight resources retain event dates separately from October 29 UTC checks.
Three source-backed crosswalks are recorded; all other queue tasks, source editions and holds remain.
Fourteen author responses and ten isolated fresh-verifier responses are measured HTTP 200 captures.
The schooling fact keeps its decade in the prose with null optional date metadata, preventing a
silent game-card omission without inventing a year. Public receipts omit bodies, personal contacts,
raw headers and local paths. Source record: batches/2026-10-29-own-source-histories.json.
Coverage remains incomplete, and no human review or Nation endorsement is implied.


## October 30 existing-government depth

Morongo, Ho-Chunk and Sault are three existing government profiles, not newly discovered Nations.
Nine new own-source facts support six short reading layers and seven direct resources. Three
previously unreviewed federal-directory crosswalks are explicitly resolved without changing
the dated source names or merging broader peoples and other governments. All 1,393 earlier facts
and their clocks remain exact; all other queue tasks and publication holds are preserved.

Thirteen author HTTP200 responses, one original Ho-Chunk www301, one pre-HTTP restricted-execution
DNS failure and nine fresh-verifier HTTP200 responses are recorded separately. The Sault author
configured 35s instead of canonical 20s; its responses completed in under 3s, and the defect is retained,
not relabeled compliant. Fresh verification used 20s. Source record:
batches/2026-10-30-own-source-depth.json. Final browser/release/live gates remain separate.


## October 31 UTC: Bay Mills And Berry Creek

Two previously directory-only government records now have own-source profiles: Bay Mills Indian Community and Berry Creek Rancheria of Tyme Maidu Indians of California. Seven new facts, four reading layers and five direct resources passed separate source-meaning/respect review and fresh verification. All 483 prior profiles, 1,402 earlier facts, check dates and existing holds remain exact. The exact source directory labels remain unchanged.

Bay Mills distinguishes October 8, 1936 ratification from November 4 approval. Berry Creek retains its own Tyme Maidu name; a detailed dated political chronology remains a research gap. Ten actual author HTTP200 responses, one pre-HTTP restricted-execution DNS failure and seven fresh-verifier HTTP200 responses are recorded separately. No human review, Nation endorsement, urgent risk or complete-coverage claim is made. Batch: `batches/2026-10-31-bay-mills-berry-creek.json`.


## November 8 UTC: Blue Lake Rancheria research handoff

The Blue Lake Rancheria, California directory record remains directory-only. The queue
now holds three proposed facts for review, covering the Rancheria's account of its 1908
reservation and restored recognition in 1983, and its sustainability department's stated
resilience priorities. November 7 retrieval dates stay separate from the historical event
years and publisher dates. Acreage and effective termination chronology need further
evidence. This handoff makes no change to published coverage or recognition categories.
Batch: `batches/2026-11-08-blue-lake-research-handoff.json`.

The November 9 independent source check found support for the three attributed claims.
The batch includes draft facts, reading layers and links to the Rancheria's own pages.
The two dated history facts are candidates for the game's history collection after
profile review and publication. The directory row and existing game cards are unchanged.

## November 10 UTC candidate build

Blue Lake Rancheria has a separately reviewed government crosswalk and a local
candidate profile with three attributed facts. Its original November 7 retrievals,
November 9 fresh checks and November 10 identity and respect review have distinct
clocks. The candidate adds two game history facts. Local Chrome review passed at phone and desktop widths. Vercel production verification passed on November 12 UTC.

The Ute Mountain Ute park history lead separates a 1972 historic district listing
from the Tribe's account of its first tours. The underlying National Register
asset and restricted location details are outside this lead. The exact source
checks are recorded in `batches/2026-11-10-ute-mountain-park-lead.json`.

## November 12 Ute Mountain Ute park history

The November 12 review adds two attributed history facts to the existing
government profile and candidate game history. The district designation is dated
May 2, 1972. The date of the first tours remains unspecified. The research record
links the park's public history and corroborating register metadata. The restricted
location stays outside the scope of the release.

Batch record `batches/2026-11-12-ute-mountain-park-review.json`.

## November 13 Bridgeport Indian Colony and Mexico research

The Bridgeport Indian Colony profile links the existing federal directory entry
to three dated or period-specific historical facts. Its prepared testimony and
the land trust statute are documented in `batches/2026-11-13-bridgeport-indian-colony.json`.

The Mexico queue records the N’dee/N’nee/Ndé letter published by INAH and the
separate Coahuila constitutional text. Connections between signatories, the
constitutional category and individual communities remain unresolved. See
`batches/2026-11-13-ndee-nnee-nde-mexico.json`.

## November 14 Buena Vista Rancheria of Me-Wuk Indians of California

The candidate adds the Rancheria as a distinct Tribal government. The Tribe's
history and preservation office describe the 1927 Rancheria purchase, the 1983
court victory, and presentation of the preservation plan
in 2010. The Bureau of Indian Affairs records the May 11, 2026 leasing ordinance
approval. The candidate registry holds 488 profiles and 1,421 raw facts.

Batch: `batches/2026-11-14-buena-vista-rancheria.json`.

## November 14 Chihuahua legislative record

The June 22 floor record confirms passage of a cultural heritage law amendment.
The June 30 record reports its June 23 transmittal to the governor. Gazette
publication and the effective date remain unverified. The legislative report
separately records a naming request attributed to Pueblo Chiricahua Apache,
Comunidad Chihuahua. The original statement and governing relationships remain
open in the Mexico queue.

Batch: `batches/2026-11-14-chihuahua-legislative-record.json`.

## November 16 Burns Paiute history and Southern Ute governance

The Burns Paiute Tribe now has a distinct candidate profile. Its own records
describe the 1878 forced march, retention of Paiute outside school in the 1920s,
and the 2017 Tribal Council language resolution. The 1972 statute establishes the
Burns Paiute Reservation in trust. See `batches/2026-11-16-burns-paiute-tribe.json`.

The Southern Ute Indian Tribe's profile adds the May 11, 2026 energy agreement
with the Department of the Interior. The approval authority covers specified
actions on reservation lands held in trust for the Tribe. See `batches/2026-11-16-southern-ute-energy-agreement.json`.
The candidate registry contains 489 profiles and 1,426 raw facts.

The dated Southern Ute flood recovery report and the local displacement notice
are recorded in `batches/2026-11-16-southern-ute-flood-recovery-lead.json`. The notice is not a live
availability check.

The Chihuahua queue tracks a separate electoral court ruling and October
implementation order, with the applicant self-identification and voting rules
scoped to those records. See `batches/2026-11-16-chihuahua-electoral-sources.json`.
Publication of the cultural heritage decree remains unresolved.

## November 17 Cabazon and Uintah and Ouray

The Cabazon Band of Cahuilla Indians has a distinct candidate profile. Its own
sources and federal records cover the 1876 reservation order, the Band’s
1980 reorganization, the 1987 Cabazon and Morongo ruling, and the 2020 EPA
approval of reservation water programs. The former federal listing is retained
for historical search. See `batches/2026-11-17-cabazon-band.json`.

The Ute Indian Tribe of the Uintah and Ouray Reservation’s 2021 agreement
with the National Park Service adds a dated historic preservation fact to its
existing profile. See `batches/2026-11-17-ute-indian-thpo-agreement.json`.
The candidate registry contains 490 profiles and 1,431 raw facts.

## November 17 Colusa and Chiricahua cultural work

The Cachil DeHe Band of Wintun Indians of the Colusa Indian Community has a
distinct candidate profile with 1941 constitutional ratification, the 2004
language book and the Community Council’s 2023 report of connections for 33
households. See `batches/2026-11-17-cachil-dehe-colusa.json`.

The Chiricahua Apache Nation’s profile records the public Nde benah exhibition
and its named community collaboration in Las Cruces. Its identity review
remains unresolved. See `batches/2026-11-17-chiricahua-nde-benah.json`.

The candidate registry contains 491 profiles and 1,435 raw facts.

## November 18 Cahto, Kwiyagat and an energy-planning exercise

The Cahto Tribe of the Laytonville Rancheria has a distinct candidate profile.
Its department-authored 2011 plan records the 1908 land establishment, the 1967
Articles of Association, the 2001 water ordinance and the 2011 to 2015 wetland
goals. Own-site certificate validation remains unresolved.
See `batches/2026-11-18-cahto-wetland-history.json`.

The Ute Mountain Ute history adds Kwiyagat Community Academy’s fall 2021 opening.
The school’s own account and audited report establish its Tribal relationship.
See `batches/2026-11-18-ute-mountain-kwiyagat.json`.

Paths To Action adds a private planning exercise using the Colusa Community
Council’s documented energy project. It asks readers to distinguish reported
results, estimates, decision authority and maintenance questions.
See `batches/2026-11-18-pathways-colusa-energy.json`.

The candidate registry contains 492 profiles and 1,440 raw facts.


## November 19 Bear River, Big Lagoon and cultural permissions

Bear River Band of the Rohnerville Rancheria has a distinct candidate profile.
Its own history records the 1910 administrative milestone and 1983 restoration.
Its public pages describe preservation and language responsibilities without
an inferred program start date. See
`batches/2026-11-19-bear-river-own-history.json`.

Big Lagoon Rancheria has a distinct candidate profile. Its own constitutional
text, published by NILL, records the 1985 governmental framework and a 1918
territorial reference. Two Feathers describes its 2002 Big Lagoon charter
and reports a May 4, 2025 youth cultural gathering. The government website
remains unidentified. See `batches/2026-11-19-big-lagoon-own-history.json`.

Paths To Action adds a hypothetical permissions register using the Bear River
office’s public role as an example. The exercise leaves access decisions with
the relevant community and custodians. See
`batches/2026-11-19-pathways-cultural-permissions.json`.

The candidate registry contains 494 profiles and 1,448 raw facts.


## November 20 Big Pine, Big Sandy and water-use planning

Big Pine Paiute Tribe of the Owens Valley has a distinct candidate profile.
Tribe-authored water standards provide the dated land-exchange account and
cultural water-use designation. EPA’s separate standards approval and the
Tribe’s Education description add governance and community context. A TAS-year
wording discrepancy remains open in the queue. See
`batches/2026-11-20-big-pine-own-history.json`.

Big Sandy Rancheria has a distinct candidate profile. Its own pages record the
1909 land-purchase milestone and describe water monitoring, environmental
education and the Head Start mission. Undated program descriptions remain
undated. See `batches/2026-11-20-big-sandy-own-history.json`.

Paths To Action adds a hypothetical water-use planning table, using Big Pine’s
dated cultural-use designation as a learning example. Community authority,
evidence gaps and qualified review remain explicit. See
`batches/2026-11-20-pathways-water-uses.json`.

The candidate registry contains 496 profiles and 1,456 raw facts.


## November 21 Big Valley, Bishop and project dependencies

Big Valley Band of Pomo Indians has a distinct candidate profile. Its own
history supplies the 1914, 1983 and 1999 milestones, and its monitoring page
describes the 2014 collaboration with Elem Indian Colony. The redirected
consultant report supplies no candidate fact. See
`batches/2026-11-21-big-valley-own-history.json`.

Bishop Paiute Tribe has a distinct candidate profile, with the legacy website
redirect documented. Its timeline’s reservation and revocation, the Cultural
Center support resolution, Education goals and dated broadband update keep
their scopes. A separate 1936/1939 exchange-chronology question remains open.
See `batches/2026-11-21-bishop-own-history.json`.

Paths To Action adds a hypothetical dependency register using the July 2026
broadband update as an example. Reported work, plans, prerequisites and proof
of usable service remain distinct. See
`batches/2026-11-21-pathways-project-dependencies.json`.

The candidate registry contains 498 profiles and 1,464 raw facts.

## Privacy of published review records

The December 2026 privacy edit replaced workstation names and identifying local paths in selected October and December review files with generic labels. Checksums for the published copies reflect those edits. Original local artifact digests and historical snapshots remain as recorded. This was a metadata edit only. It did not add a review, change a finding or grant approval for publication.
