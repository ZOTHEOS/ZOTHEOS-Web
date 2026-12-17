# ZOTHEOS Web

[Explore the website](https://zotheos.org/) · [Check desktop release status](https://zotheos.org/download)

I’m David Garcia, the designer and developer behind ZOTHEOS. When three accounts repeat a claim, I want to know whether I’m looking at three independent sources or one story told three times. That question shapes how I build tools for people to check evidence and decide what to trust.

This repository contains the **public website**, its source records and the tools that build and check it. The offline desktop software is developed separately and is in internal testing. The website shows an illustrative walkthrough. There’s no desktop installer or model download in this repository.

## Explore the work

You can start in a browser without installing anything.

- [Walk through the council](https://zotheos.org/#council-story) to see how the Analyst, Humanist and Skeptic approach a question. Even when all three agree, the evidence still matters.
- [Explore Nations](https://zotheos.org/nations) to follow a profile back to its sources. The [research notes](data/nations/research/README.md) explain how missing information and unresolved questions are tracked.
- [Visit the Theater](https://zotheos.org/theater) to find films and follow official viewing links. The website uses online media services. Loading thumbnails or previews can contact those providers before you press Play.

## Read the source

Start with [the home page](index.html), [the Nations build script](tools/nations_build.py) or [the Theater collection](data/theater/films.json). The [tests](tools/tests/) cover how the site handles source records, display and interaction.

For reuse, see the [repository license](LICENSE) and [font documentation](docs/FONTS.md). Linked films and external materials have their own publishers and terms.

[Report a security or privacy concern privately](SECURITY.md).

## Theater implementation notes

The Theater at `/theater` is generated from `data/theater/films.json` by
`python tools/theater_build.py` (`--check` detects stale output). It contains
original short summaries, official viewing destinations, source dates and
clear distinctions between films, trailers, excerpts and information pages.
`data/theater/research_queue.json` retains unresolved recording matches and
availability failures. No film media or poster artwork is rehosted.

The page loads fonts, abstract artwork and code locally. Provider thumbnails and
one selected ready player contact their providers automatically. Eligible YouTube
and Vimeo previews start muted when the screen and controls are visible, then
pause outside view or when the tab is hidden. Poster and Next Story selections
remain muted previews, capped at 15 seconds on phones and 45 seconds on desktop.
Actual Play, Sound or native playback controls take deliberate control. Manual
Pause stays paused until Play. Still, device reduced motion and Save-Data prevent
automatic previews. Difficult-content, audio-led and uncertain-caption holds wait
for Play; National Film Board and PBS use native provider controls. No Load or
Unload step is needed. Selecting an external-only story removes the player and
retains its official viewing link.
A publisher metadata response is not a promise of regional access, accurate
captions or a full-film editorial review.

Each story has a native `/theater#film-<id>` link. Opening it selects that record
without silently loading a different featured player first. A source-only link
creates no player. Ordinary selection and filters do not rewrite URL history or
persist searches. The Where To Watch facet distinguishes configured Watch Here
players from Official Site destinations; viewing restrictions remain visible.
Without JavaScript, the featured player and every official source/story link
remain in the static page.
The Nations build refreshes the Theater after shared fonts change. Both refresh
workflows stage its generated HTML. Route-specific security permits approved
players only on the Theater; other routes keep their existing frame restrictions.
Run the independent renderer/player contract with
`python -m pytest tools/tests/test_theater_acceptance.py -q` and run the full
website test suite before publication.

The build-time `caption_tracks.json` sidecar retains dated caption observations;
`preview_policy.json` records preview holds. Neither certifies caption accuracy or
complete-film review. Current player reports determine Sound and caption labels.
The Theater keeps the shared themes, motion, intensity and translation controls.
The stepped light frame is original project geometry, with no claim to traditional
or ceremonial meaning. No generated video loop or additional media provider is
required by this implementation.

The independent muted-preview, command-order, selection-boundary and reading-layout
contracts are in `tools/tests/test_theater_presentation_acceptance.py`,
`test_theater_command_order.py`, `test_theater_story_preview_boundaries.py` and
`test_theater_translation_layout.py`. Run the full website suite before publication.

## Nations directory links

The Nations directory's Link To This Search writes only `q` (200 characters or
fewer), an allowlisted `inventory` and `ready=1`, ending in `#directoryNames`.
Typing updates the link, not the address bar or history. Opening such a URL,
or returning to it with Back/Forward, applies those filters (omitted means
default); in-page links such as Browse Matching Names keep current edits. Load
restoration is announced; unknown parameters are ignored and
malformed or oversized ones are reported and left out. A record or inventory
fragment keeps its older meaning and takes precedence over these parameters.
Contracts: `tools/tests/test_directory_share_link.py`.
