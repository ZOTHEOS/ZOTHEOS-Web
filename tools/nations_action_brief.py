"""Private, browser-only preparation for a single decision. No submitted form or source lookup.

Only public pathway context is embedded. The editor serializes reader text with textContent,
keeps typing in memory, and writes its one storage key only after an explicit Save click.
"""
from html import escape
import json
from pathlib import Path

import nations_pathways as P

ROUTE = "/nations/action-brief"
STORAGE_KEY = "zotheos_action_brief_v1"
FIELDS = [
    ("issue", "One issue or question", 600, "What needs attention? Keep this to one issue."),
    ("decision", "The decision you want", 600, "Describe one concrete decision or change to discuss."),
    ("body", "Responsible body or institution", 300, "Who might be able to decide? An unknown is useful to record."),
    ("authority", "Authority and its evidence", 900, "Which current rule, published process or source establishes that role? Separate evidence from your assumptions."),
    ("nextstep", "One next step you choose", 600, "Name a bounded preparation step and what would let you take it."),
    ("unknowns", "What remains unknown or disputed", 900, "Include eligibility, deadlines, resources or claims that still need checking."),
    ("reviewer", "The review you need", 250, "Name a role or kind of qualified reviewer. A person's identity is not required."),
    ("permissions", "Permission and privacy questions", 700, "Who needs to authorize the work? What must stay out of any shared copy?"),
]


def public_templates(root, model):
    """The same hold-aware public chapters as the guide and its printable sheets."""
    _, chapters, _ = P.load(root, model)
    return [{key: chapter[key] for key in ("id", "title", "deliverable", "verify")} for chapter in chapters]


def script_json(value):
    """JSON for a raw-text script element; no record can close it or introduce markup."""
    return (json.dumps(value, ensure_ascii=False, separators=(",", ":"))
            .replace("&", "\\u0026").replace("<", "\\u003c").replace(">", "\\u003e")
            .replace("\u2028", "\\u2028").replace("\u2029", "\\u2029"))


def render(root, model):
    """Return (body, exact extra script bodies) for a separate hash-only CSP group."""
    e = escape
    templates = public_templates(root, model)
    partials = Path(root) / "tools/nations/partials"
    css = (partials / "action-brief.css").read_text(encoding="utf8")
    js = (partials / "action-brief.js").read_text(encoding="utf8")
    config = script_json({"version": 1, "templates": templates})
    out = ['<style>' + css + '</style>', '<div class="ab-page">',
           '<header class="ab-hero"><p class="eyebrow">Paths To Action · Private preparation</p>',
           '<h1 class="page-h">Action Brief Builder</h1>',
           '<p class="ab-lede">Turn one issue into a clear ask. Keep the evidence beside it, make the unknowns visible, and choose a next step you control.</p>',
           '<ol class="ab-route" aria-label="A preparation sequence"><li><span>01</span> Name the decision</li><li><span>02</span> Keep the evidence</li><li><span>03</span> Choose the review</li></ol>',
           '<p class="ab-back"><a href="/nations/paths-to-action">Read Paths To Action</a><span>Prepare here. Decide with the people and institutions concerned.</span></p></header>',
           '<aside class="ab-privacy" aria-labelledby="ab-privacy-title"><h2 id="ab-privacy-title">Your draft, your choice</h2>',
           '<p>ZOTHEOS does not send this brief to a server. Typing stays in this tab; it is not saved by this tool unless you choose Save On This Device. The site separately stores appearance preferences. Your browser or shared device may keep its own records.</p>',
           '<p>Keep confidential, protected, personal and community-restricted material out of public or shared briefs. Check current authority, eligibility, deadlines and permission with the relevant body. This tool does not submit an application, represent a Nation, verify your evidence or guarantee an outcome.</p></aside>',
           '<div id="ab-workspace" class="ab-workspace" hidden>',
           '<nav class="ab-jump" aria-label="Brief workspace"><a href="#ab-editor">Go To Editor</a><a href="#ab-preview">Go To Preview</a><span>Session draft · No autosave</span></nav>',
           '<div class="ab-layout"><section id="ab-editor" class="ab-editor" aria-labelledby="ab-editor-title" tabindex="-1">',
           '<div class="ab-section-heading"><p class="eyebrow">01 / Prepare</p><h2 id="ab-editor-title">Make the question specific.</h2><p>All fields are optional. Empty fields remain visible as questions to resolve. No personal identity or demographic information is required.</p></div>',
           '<div class="ab-template"><label for="ab-template">Optional planning guide</label>',
           '<select id="ab-template"><option value="">Start without a template</option>']
    out.extend('<option value="' + e(t['id'], quote=True) + '">' + e(t['title']) + '</option>' for t in templates)
    out += ['</select><p class="ab-help">Selecting a guide changes the prompts below, never your writing.</p>',
            '<div id="ab-template-context" class="ab-template-context" hidden><h3 id="ab-template-title"></h3><p id="ab-template-deliverable"></p><ul id="ab-template-verify"></ul><a id="ab-template-link" href="/nations/paths-to-action">Read This Pathway</a></div></div>',
            '<fieldset class="ab-fieldset"><legend>The issue and who can act</legend>']
    for key, label, limit, help_text in FIELDS[:4]:
        out.append(field(key, label, limit, help_text))
    out += ['</fieldset><fieldset class="ab-fieldset"><legend>Three source notes</legend>',
            '<p class="ab-help">Record an exact reference and the date you read it. An address is optional. Addresses are plain text here: this tool does not open or check them. Use HTTPS without sign-in credentials.</p>']
    for number in range(1, 4):
        prefix = 'ab-source-' + str(number)
        out += ['<fieldset class="ab-source"><legend>Source ' + str(number) + '</legend>',
                '<label for="' + prefix + '-title">Title or exact reference</label>',
                '<input id="' + prefix + '-title" type="text" maxlength="200" autocomplete="off" spellcheck="false">',
                '<label for="' + prefix + '-url">HTTPS address (optional)</label>',
                '<input id="' + prefix + '-url" type="url" maxlength="1200" inputmode="url" autocomplete="off" spellcheck="false" aria-describedby="' + prefix + '-error">',
                '<p class="ab-error" id="' + prefix + '-error" hidden></p>',
                '<label for="' + prefix + '-date">Date you read it</label>',
                '<input id="' + prefix + '-date" type="date" autocomplete="off">',
                '<label for="' + prefix + '-note">What it supports, and its limits</label>',
                '<textarea id="' + prefix + '-note" rows="3" maxlength="450" autocomplete="off"></textarea></fieldset>']
    out += ['</fieldset><fieldset class="ab-fieldset"><legend>A next step and its boundaries</legend>']
    for key, label, limit, help_text in FIELDS[4:]:
        out.append(field(key, label, limit, help_text))
    out += ['<div class="ab-field"><label for="ab-verifydate">Next date to verify requirements</label>',
            '<p class="ab-help" id="ab-verifydate-help">A date you choose to re-check, not a verified official deadline.</p>',
            '<input id="ab-verifydate" type="date" aria-describedby="ab-verifydate-help" autocomplete="off"></div></fieldset>',
            '<div class="ab-storage"><h3>Keep a copy only when you choose.</h3><p>A saved copy is readable by someone with access to this browser. Downloaded and printed copies have their own storage and sharing risks.</p>',
            '<div class="ab-buttons"><button type="button" id="ab-save">Save On This Device</button><button type="button" id="ab-load">Load Saved Copy</button><button type="button" id="ab-remove">Clear Saved Copy</button></div>',
            '<p class="ab-feedback" id="ab-device-feedback" role="status" aria-live="polite" aria-atomic="true"></p>',
            '<p class="ab-help">Load replaces the editor after checking the saved format. Clear Saved Copy removes only this tool’s saved copy; it keeps your current writing. Closing or reloading this tab loses unsaved writing.</p></div></section>',
            '<div class="ab-preview-column"><div class="ab-section-heading"><p class="eyebrow">02 / Review</p><h2>A brief you can read back.</h2><p>The preview follows your writing. It is a draft for review, not a completed action.</p></div>',
            '<div class="ab-export"><div class="ab-buttons"><button type="button" id="ab-download">Download TXT</button><button type="button" id="ab-print">Print Brief</button></div>',
            '<p class="ab-feedback" id="ab-export-feedback" role="status" aria-live="polite" aria-atomic="true"></p>',
            '<p class="ab-help">Plain text or print. Read every field and decide what can be shared before using either copy.</p></div>',
            '<article class="ab-preview" id="ab-preview" aria-labelledby="ab-preview-title" tabindex="-1">',
            '<header class="ab-preview-head"><p class="eyebrow">ZOTHEOS / Reader-prepared draft</p><h2 id="ab-preview-title">One decision. Evidence beside it.</h2>',
            '<p>Private preparation · Not submitted · Evidence not automatically verified</p></header>',
            '<p class="ab-preview-template" id="ab-preview-template">No template selected</p><div id="ab-preview-content"></div>',
            '<footer class="ab-preview-foot"><p>Check current authority, eligibility, deadlines and permission. Exclude confidential or protected material from shared copies. This brief is not legal advice, representation, community consent or a submitted application.</p>',
            '<p>Preparation tool: zotheos.org/nations/action-brief</p></footer></article>',
            '<p class="ab-preview-return"><a href="#ab-editor">Back To Editor</a></p></div></div>',
            '<p class="ab-status" id="ab-status" role="status" aria-live="polite" aria-atomic="true">Ready. Typing is not saved automatically.</p></div>',
            '<noscript><p class="ab-nojs">JavaScript is off. The interactive editor needs it to keep your draft in this browser. Use a blank printable sheet below and fill it offline.</p></noscript>',
            '<details class="ab-fallback"><summary>Prefer a blank printable sheet?</summary><p>Each sheet opens without JavaScript. Fill it offline in a place you control.</p><ul>']
    out.extend('<li><a href="/nations/brief/' + e(t['id'], quote=True) + '">' + e(t['title']) + '</a></li>' for t in templates)
    out += ['</ul><a href="/static/nations/action-brief.txt" download>Download The Blank General Brief</a></details>',
            '<script id="ab-config" type="application/json">' + config + '</script>', '<script>' + js + '</script>', '</div>']
    return '\n'.join(out), [config, js]


def field(key, label, limit, help_text):
    e = escape
    return ('<div class="ab-field"><label for="ab-' + key + '">' + e(label) + '</label>'
            '<p class="ab-help" id="ab-' + key + '-help">' + e(help_text) + '</p>'
            '<textarea id="ab-' + key + '" rows="' + ('3' if limit <= 600 else '4') + '" maxlength="' + str(limit)
            + '" aria-describedby="ab-' + key + '-help" autocomplete="off"></textarea></div>')
