"""Source-linked practical reading. No browser code or submissions. Links include a separate private preparation editor."""
from datetime import date, datetime, timezone
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

import zth_art as A

ID = re.compile(r'[a-z][a-z0-9]*(?:-[a-z0-9]+)*')
SCOPES = {'website-now': 'Website Now', 'reader-controlled': 'Work You Control', 'future-app': 'Proposed App Workflow'}
# Living Gallery piece 1 (tools/zth_art.py). One source for the guide's method: the Climb, the homepage door and the tests.
METHOD = ('Choose A Need', 'Check The Evidence', 'Prepare A Concrete Ask', 'Decide And Review')
METHOD_LABEL = 'From Reading To A Decision'
# The plain Climb leaves its fourth slot open between two ticks; only the stepped variant draws an open riser.
CLIMB_CAPTIONS = {False: 'The last step is left open. The decision stays with the people it affects.',
                  True: 'The last step is drawn open. The decision stays with the people it affects.'}
LANES_TITLE = 'How Each Step Is Marked'
# Each note defines its lane in one line and repeats neither the lane's name nor the capabilities section below it.
LANE_NOTES = {'website-now': 'Start on this website today.', 'reader-controlled': 'Done by you, in a place you control.',
              'future-app': 'A design proposal, not a released service.'}
if list(LANE_NOTES) != list(SCOPES):
    raise ValueError('pathways: every step scope needs one lane note, in the same order')
# Living Gallery piece 2: a chapter's optional plate draws its deliverable in the deliverable's own words.
PLATE_KEYS = {'name', 'parts', 'kept_out'}
# The note under a download beside a plate: the file is a blank planning aid, not the finished thing the plate draws.
DOWNLOAD_NOTE = 'Plain text. Blank fields to help you prepare it. Fill offline in a place you control.'
# Living Gallery piece 3: each public chapter's plain-text brief, line for line, as a printable page.
SITE = 'https://zotheos.org'
BLANK = '____________________'
SHEET_LINK = 'Open The Printable Sheet'
SHEET_DOWNLOAD = 'Download This Pathway Brief'
SHEET_TITLE_FONT = '/static/fonts/instrument-serif-italic-latin.woff2'
SHEET_NOTE = 'This page has no form or upload and does not receive your answers. Use your browser’s Print option to print this sheet.'

def text(value, limit=2000):
    if not isinstance(value, str) or not value.strip() or len(value) > limit or any(ord(c) < 32 and c not in '\n\t' for c in value):
        raise ValueError('pathways: invalid or oversized text')
    return value

def ident(value):
    if not isinstance(value, str) or len(value)>80 or not ID.fullmatch(value):
        raise ValueError('pathways: invalid identifier')
    return value

def calendar(value):
    if not isinstance(value,str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}',value):
        raise ValueError('pathways: invalid date')
    try: parsed=date.fromisoformat(value)
    except ValueError as error: raise ValueError('pathways: invalid date') from error
    if parsed>datetime.now(timezone.utc).date(): raise ValueError('pathways: future date')
    return value

def address(value):
    text(value,2000)
    try:
        p=urlsplit(value)
        if p.scheme!='https' or not p.hostname or p.username is not None or p.password is not None or p.port not in (None,443) or p.netloc.endswith(':'):
            raise ValueError('pathways: invalid HTTPS source')
        if '\\' in value or any(c.isspace() or ord(c)<33 or ord(c)==127 for c in value):
            raise ValueError('pathways: invalid URL characters')
    except (TypeError,ValueError) as error: raise ValueError('pathways: invalid source URL') from error
    return value

def array(value, minimum=0, maximum=32):
    if not isinstance(value,list) or not minimum<=len(value)<=maximum:
        raise ValueError('pathways: invalid bounded list')
    return value

def strings(value, minimum=1, maximum=12):
    for item in array(value,minimum,maximum): text(item)
    return value

def plate(value, deliverable):
    """A plate draws the deliverable as a sheet. Every word on it is copied from the deliverable sentence: the name, then
    each part, then any kept-out phrase, each found as whole words, with the same case, in the sentence's order. A plate
    that keeps information out lists no parts (pathway 06 shows its privacy rule and nothing more). Fails closed."""
    if not isinstance(value,dict) or not {'name','parts'}<=set(value)<=PLATE_KEYS:raise ValueError('pathways: invalid plate fields')
    parts=strings(value['parts'],0,8)
    words=[value['name'],*parts]+([value['kept_out']] if 'kept_out' in value else [])
    for word in words:
        text(word,180)
        if word!=' '.join(word.split()):raise ValueError('pathways: plate words need single spaces and no padding')
        # A hyphenated compound stays on one line on the plate; 28 letters still fits a 320 px screen.
        if any('-' in w and len(w)>28 for w in word.split(' ')):raise ValueError('pathways: a hyphenated plate word exceeds 28 characters')
    if 'kept_out' in value and parts:raise ValueError('pathways: a plate that keeps information out lists no parts')
    if 'kept_out' not in value and not 2<=len(parts)<=8:raise ValueError('pathways: a plate needs 2 to 8 parts')
    if len(set(words))!=len(words):raise ValueError('pathways: duplicate plate words')
    position=0
    for word in words:
        found=re.compile(r"(?<![\w'’-])"+re.escape(word)+r"(?![\w'’-])").search(deliverable,position)
        if not found:raise ValueError('pathways: plate words must be copied from the deliverable, whole and in order')
        position=found.end()
    return value

def load(root, model):
    path=Path(root)/'data/nations/pathways.json'
    if path.stat().st_size>128*1024: raise ValueError('pathways: catalogue exceeds128KiB')
    data=json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(data,dict) or type(data.get('version')) is not int or data['version']!=1:
        raise ValueError('pathways: unsupported version')
    text(data.get('title'),180);strings(data.get('intro'),1,4)
    capabilities=data.get('capabilities')
    if not isinstance(capabilities,dict): raise ValueError('pathways: missing capability boundaries')
    for key in ('now','limits','future'): strings(capabilities.get(key),1,8)
    known={n['id']:{f['id'] for f in n['facts']} for n in model.raw['nations']}
    sources={}
    for source in array(data.get('sources'),1,32):
        if not isinstance(source,dict):raise ValueError('pathways: invalid source')
        sid=ident(source.get('id'))
        if sid in sources:raise ValueError('pathways: duplicate source')
        text(source.get('title'),250);text(source.get('publisher'),250)
        address(source.get('url'));calendar(source.get('reviewed'))
        if 'as_of' in source:calendar(source['as_of'])
        if 'nation' in source and (not isinstance(source['nation'],str) or source['nation'] not in known):raise ValueError('pathways: unknown source Nation')
        sources[sid]=source
    def references(value):
        refs=array(value,1,8)
        if any(not isinstance(s,str) or s not in sources for s in refs) or len(set(refs))!=len(refs):
            raise ValueError('pathways: unknown or duplicate source reference')
        return refs
    chapters=[]; seen=set()
    for item in array(data.get('chapters'),1,12):
        if not isinstance(item,dict):raise ValueError('pathways: invalid chapter')
        cid=ident(item.get('id'))
        if cid in seen:raise ValueError('pathways: duplicate chapter')
        seen.add(cid)
        text(item.get('title'),180);text(item.get('intro'))
        text(item.get('deliverable'));text(item.get('reflection'));strings(item.get('verify'),1,8)
        if 'plate' in item:plate(item['plate'],item['deliverable'])
        required=set(references(item.get('source_ids')))
        for step in array(item.get('steps'),1,8):
            if not isinstance(step,dict) or not isinstance(step.get('scope'),str) or step['scope'] not in SCOPES:raise ValueError('pathways: invalid step scope')
            text(step.get('title'),180);text(step.get('text'))
            required.update(references(step.get('source_ids')))
        for example in array(item.get('examples',[]),0,4):
            if not isinstance(example,dict) or not isinstance(example.get('nation'),str) or example['nation'] not in known:raise ValueError('pathways: unknown example Nation')
            facts=array(example.get('fact_ids'),1,4)
            if any(not isinstance(f,str) for f in facts) or len(facts)!=len(set(facts)) or not set(facts)<=known[example['nation']]:
                raise ValueError('pathways: unknown, empty or duplicate example fact')
            if 'practice' in example:
                practice=example['practice']
                if not isinstance(practice,dict) or set(practice)!={'question','steps','boundary','reflection'}:
                    raise ValueError('pathways: invalid practice fields')
                for key in ('question','boundary','reflection'):text(practice[key])
                strings(practice['steps'],1,8)
        # All required evidence is validated first. Named source holds hide the complete dependent chapter.
        if any(sources[s].get('nation') and sources[s]['nation'] not in model.by_id for s in required):continue
        chapters.append(item)
    visible_sources={sid:s for sid,s in sources.items() if not s.get('nation') or s['nation'] in model.by_id}
    return data,chapters,visible_sources

def stamp(value):
    return '<time datetime="'+escape(value,quote=True)+'">'+date.fromisoformat(value).strftime('%d %b %Y').lstrip('0')+'</time>'

def ext(url,label):
    return '<a href="'+escape(url,quote=True)+'" target="_blank" rel="noopener noreferrer">'+escape(label)+'</a>'

def visible_examples(chapter, model):
    result=[]
    for example in chapter.get('examples',[]):
        nation=model.by_id.get(example['nation'])
        if not nation:continue
        facts={f['id']:f for f in nation['facts']}
        if all(fid in facts for fid in example['fact_ids']):
            result.append((example,nation,[facts[fid] for fid in example['fact_ids']]))
    return result


def lane_key():
    """The key to the three lanes, under the Climb and on its column grid. Each row is drawn as a step is drawn (its
    left rule and its mark), so it teaches both codes at once."""
    rows=''.join('<div class="pw-'+escape(key,quote=True)+'"><dt>'+A.lane_mark(key)+escape(name)+'</dt><dd>'+escape(LANE_NOTES[key])+'</dd></div>'
                 for key,name in SCOPES.items())
    return ('<div class="pw-lanes" role="group" aria-labelledby="pw-lanes-title"><p class="eyebrow" id="pw-lanes-title">'
            +escape(LANES_TITLE)+'</p><dl>'+rows+'</dl></div>')


def render(root, model):
    data,chapters,sources=load(root,model);e=escape
    cases={c['id']:visible_examples(c,model) for c in chapters}
    out=['<div class="pathways">','<header class="pw-hero">',
         '<p class="eyebrow">Truth · Dignity · Sovereignty</p><h1 class="page-h">'+e(data['title'])+'</h1>']
    out.extend('<p class="pw-lede">'+e(p)+'</p>' for p in data['intro'])
    out+=['<div class="pw-entry"><a class="pill" href="#pw-chapters">Choose A Starting Point ↓</a>',
          '<a class="pill" href="/nations/action-brief">Open The Action Brief Builder ↗</a>',
          '<a class="txt-link" id="pw-brief" href="/static/nations/action-brief.txt" download>Download The Action Brief ↗</a></div>',
          A.climb(METHOD,METHOD_LABEL,CLIMB_CAPTIONS[A.stepped()])+lane_key()+'</header>',
          '<section class="pw-capabilities" aria-label="What Is Available And What Is Proposed">']
    for key,title in [('now','Available On This Website'),('limits','Clear Boundaries'),('future','App Workflows Are Proposed')]:
        out.append('<div class="pw-capability"><p class="eyebrow">'+e(title)+'</p>')
        out.extend('<p>'+e(p)+'</p>' for p in data['capabilities'][key]);out.append('</div>')
    out.append('</section>')
    if any(cases.values()):
        out+=['<section class="pw-case-index" aria-label="Examples In This Guide"><div><p class="eyebrow">From Evidence To A Useful Question</p><h2>Start With A Sourced Example.</h2><p>Read what a Nation has published, then try a hypothetical planning exercise. These are learning examples, not ZOTHEOS interventions, promised outcomes or permission to act for a Nation.</p></div><ul>']
        for c in chapters:
            if cases[c['id']]:
                names=', '.join(n['name'] for _,n,_ in cases[c['id']])
                out.append('<li><a href="#pw-cases-'+e(c['id'],quote=True)+'"><span>'+e(c['title'])+'</span><small>'+e(names)+'</small><span aria-hidden="true">↓</span></a></li>')
        out.append('</ul></section>')
    out+=['<div class="pw-layout" id="pw-chapters"><nav class="pw-index" aria-label="In This Guide"><p class="eyebrow">Choose A Starting Point</p><ol>']
    out.extend('<li><a href="#pw-'+e(c['id'],quote=True)+'">'+e(c['title'])+'</a></li>' for c in chapters)
    out+=['</ol><p>One continuous guide. Every chapter is open to read.</p></nav><div class="pw-reading">']
    for number,c in enumerate(chapters,1):
        target='pw-'+c['id']
        out+=['<section class="pw-chapter" aria-labelledby="'+e(target,quote=True)+'">',
              '<p class="eyebrow pw-eyebrow">Pathway '+str(number).zfill(2)+'<span class="sr-only"> of '+str(len(chapters))+'</span>'+A.here(number,len(chapters))+'</p>'
              '<h2 id="'+e(target,quote=True)+'" tabindex="-1">'+e(c['title'])+'</h2>',
              '<p class="pw-intro">'+e(c['intro'])+'</p>']
        out.append('<div class="pw-shortcuts" role="group" aria-label="'+e('In This Pathway: '+c['title'],quote=True)+'">')
        routes=[('pw-prepare-'+c['id'],'Prepare A Brief')]
        if cases[c['id']]:routes.append(('pw-cases-'+c['id'],'Sourced Examples'))
        routes.append(('pw-sources-'+c['id'],'Sources And Further Reading'))
        for anchor,label in routes:
            out.append('<a href="#'+e(anchor,quote=True)+'" aria-label="'+e(label+' For '+c['title'],quote=True)+'">'+e(label)+'</a>')
        out.append('</div><div class="pw-steps">')
        for step in c['steps']:
            out+=['<article class="pw-step pw-'+e(step['scope'],quote=True)+'"><p class="pw-scope">'+A.lane_mark(step['scope'])+SCOPES[step['scope']]+'</p>',
                  '<h3>'+e(step['title'])+'</h3><p>'+e(step['text'])+'</p></article>']
        # The plate (original art, aria-hidden) draws the deliverable; the exact sentence follows it as its caption.
        made=(A.plate(c['plate'])+'<p class="pw-plate-caption">'+e(c['deliverable'])+'</p>') if 'plate' in c else '<p>'+e(c['deliverable'])+'</p>'
        note=DOWNLOAD_NOTE if 'plate' in c else 'Plain text. One pathway. Fill offline in a place you control.'
        out+=['</div><div class="pw-result'+(' pw-with-plate' if 'plate' in c else '')+'"><h3 class="pw-section-title" id="pw-prepare-'+e(c['id'],quote=True)+'" tabindex="-1">Something You Can Prepare</h3>'+made+'<a class="pw-sheet" href="/nations/action-brief?path='+e(c['id'],quote=True)+'" aria-label="'+e('Open The Action Brief Builder: '+c['title'],quote=True)+'">Open The Action Brief Builder ↗</a><a class="pw-chapter-download" href="/static/nations/action-brief-'+e(c['id'],quote=True)+'.txt" download aria-label="'+e('Download The '+c['title']+' Brief',quote=True)+'">Download This Pathway Brief ↗</a><span class="pw-download-note">'+note+'</span><a class="pw-sheet" href="/nations/brief/'+e(c['id'],quote=True)+'" aria-label="'+e(SHEET_LINK+': '+c['title'],quote=True)+'">'+SHEET_LINK+'</a></div>',
              '<div class="pw-verify"><h3>Who Decides And What To Verify</h3><ul>']
        out.extend('<li>'+e(p)+'</li>' for p in c['verify'])
        out+=['</ul></div><aside class="pw-reflection" aria-label="Reflection"><span class="eyebrow">Reflection</span><p>'+e(c['reflection'])+'</p></aside>']
        if cases[c['id']]:
            out.append('<section class="pw-cases" aria-label="Sourced Examples"><h3 class="pw-case-heading" id="pw-cases-'+e(c['id'],quote=True)+'" tabindex="-1">A Published Account. A Practical Starting Point.</h3>')
        for example,nation,facts in cases[c['id']]:
            out.append('<article class="pw-example"><p class="eyebrow">From The Nation&#39;s Own Published Account</p><h3><a href="/nations/'+e(nation['id'],quote=True)+'">'+e(nation['name'])+'</a></h3>')
            for fact in facts:
                receipt=ext(address(fact['url']),fact['title'])+' · '+e(fact['publisher'])
                receipt+=(' · Checked By A Person On ' if fact.get('human') else ' · Checked ')+stamp(fact['date'])
                if fact.get('as_of'):receipt+=' · As Of '+e(str(fact['as_of']))
                if fact.get('grace') and fact.get('note'):
                    receipt+=' · The tool could not reach the page on '+stamp(fact['note'])
                out.append('<article class="pw-example-fact"><p>'+e(fact['text'])+'</p><p class="pw-receipt">'+receipt+'</p></article>')
            if 'practice' in example:
                practice=example['practice']
                out+=['<section class="pw-practice" aria-label="Hypothetical Planning Exercise"><p class="pw-scope pw-reader-controlled">Hypothetical Planning Exercise · '+A.lane_mark('reader-controlled')+'Work You Control</p><h4>Try This With The Evidence</h4>',
                      '<p class="pw-question">'+e(practice['question'])+'</p><ol>']
                out.extend('<li>'+e(step)+'</li>' for step in practice['steps'])
                out+=['</ol><p class="pw-boundary"><strong>What This Does Not Establish</strong> '+e(practice['boundary'])+'</p>',
                      '<p class="pw-practice-reflection"><strong>Reflect</strong> '+e(practice['reflection'])+'</p>',
                      '<a class="pw-brief-link" href="#pw-brief">Use The Blank Action Brief ↑</a></section>']
            out.append('</article>')
        if cases[c['id']]:out.append('</section>')
        refs=list(dict.fromkeys(c['source_ids']+[s for step in c['steps'] for s in step['source_ids']]))
        out.append('<div class="pw-sources"><h3 id="pw-sources-'+e(c['id'],quote=True)+'" tabindex="-1">Sources And Further Reading</h3><ul>')
        for sid in refs:
            source=sources[sid]
            out.append('<li>'+ext(source['url'],source['title'])+'<span>'+e(source['publisher'])+' · Source Checked '+stamp(source['reviewed'])+((' · Context Dated '+stamp(source['as_of'])) if source.get('as_of') else '')+'</span></li>')
        out+=['</ul><p>Sources support the stated context. Planning steps and proposed workflows are ZOTHEOS suggestions; they are not endorsements by the cited organizations.</p></div>',
              '<a class="pw-back" href="#pw-chapters">Back To The Guide ↑</a></section>']
    out+=['</div></div><section class="pw-next" aria-labelledby="pw-next-title"><h2 id="pw-next-title">Choose One Useful Next Step.</h2>',
          '<p>Use the blank brief to record the question, the people with authority, the sources and what still needs checking. Fill it offline in a place you control. This page has no form or upload and does not receive your answers.</p>',
          '<div class="pw-links"><a class="pill" href="/nations/directory">Find A Nation’s Own Sources</a><a class="pill" href="/nations/resources">Keep Reading</a><a class="pill" href="/nations/for-nations">Corrections From Nations</a><a class="pill" href="/nations/coverage">Coverage And Gaps</a><a class="pill" href="/download">App Release Status</a></div>',
          '<p class="pw-receipt">Read online or use your browser’s Print option to keep a reading copy. Source-check dates use UTC and record when a source was read; they do not make every rule, program or historical statement current.</p></section></div>']
    return '\n'.join(out)

def action_brief(root, model):
    data,chapters,sources=load(root,model)
    out=['ZOTHEOS | ACTION BRIEF','https://zotheos.org/nations/paths-to-action','',
         'A blank planning aid. Write offline in a place you control. This is not a submitted application, legal advice, community consent or a completed action.','',
         'Question or need: ____________________','Who is affected: ____________________',
         'Who has authority to decide and authorize this work: ____________________',
         'Requested change: ____________________','Sources, exact page references and actual check dates: ____________________',
         'What remains uncertain or disputed: ____________________','Permissions and information that must stay private: ____________________',
         'Verified deadline / next review date and source: ____________________','Responsible person or institution: ____________________',
         'Resources and ongoing responsibilities: ____________________','How affected people will evaluate, correct or stop the work: ____________________',
         'Next step I choose: ____________________','', 'PATHWAYS IN THIS EDITION','']
    for c in chapters:
        out+=[c['title'],'Prepare: '+c['deliverable'],'Reflect: '+c['reflection']]
        for sid in dict.fromkeys(c['source_ids']+[sid for step in c['steps'] for sid in step['source_ids']]):
            s=sources[sid];out.append(s['title']+' | '+s['url']+' | Source checked '+s['reviewed'])
        out.append('')
    out+=['Proposed app workflows are not released services. Check the original sources and current requirements with appropriate local expertise.','']
    return '\n'.join(out)


def _chapter_brief_text(chapter, sources):
    out=['ZOTHEOS | PATHWAY ACTION BRIEF', chapter['title'],
         'https://zotheos.org/nations/paths-to-action#pw-'+chapter['id'], '',
         'A blank planning aid. Write offline in a place you control. This is not a submitted application, legal advice, community consent or a completed action.',
         'The website does not receive these answers. Keep sensitive information private and check permission before sharing any records.', '',
         'Question or need: ____________________', 'Who is affected: ____________________',
         'Who has authority to decide and authorize this work: ____________________',
         'Requested change: ____________________', 'Sources, exact page references and actual check dates: ____________________',
         'What remains uncertain or disputed: ____________________',
         'Permissions and information that must stay private: ____________________',
         'Verified deadline / next review date and source: ____________________',
         'Responsible person or institution: ____________________',
         'Resources and ongoing responsibilities: ____________________',
         'How affected people will evaluate, correct or stop the work: ____________________',
         'Next step I choose: ____________________', '', 'SOMETHING YOU CAN PREPARE',
         chapter['deliverable'], '', 'WHO DECIDES AND WHAT TO VERIFY']
    out.extend(str(i)+'. '+value for i,value in enumerate(chapter['verify'],1))
    out+=['', 'REFLECTION', chapter['reflection'], '', 'SOURCES AND DATES']
    refs=dict.fromkeys(chapter['source_ids']+[sid for step in chapter['steps'] for sid in step['source_ids']])
    for sid in refs:
        source=sources[sid]
        line=source['title']+' | '+source['publisher']+' | '+source['url']+' | Source checked '+source['reviewed']
        if source.get('as_of'):line+=' | Context dated '+source['as_of']
        out.append(line)
    out+=['', 'Proposed app workflows are not released services. Check original sources and current requirements with appropriate local expertise.',
          'Planning questions are ZOTHEOS suggestions, not endorsement by a Nation or the cited organizations.', '']
    return '\n'.join(out)


def chapter_brief(root, model, chapter_id):
    _,chapters,sources=load(root,model)
    ident(chapter_id)
    chapter=next((c for c in chapters if c['id']==chapter_id),None)
    if chapter is None:raise ValueError('pathways: chapter is unknown or not public')
    return _chapter_brief_text(chapter,sources)


def chapter_briefs(root, model):
    _,chapters,sources=load(root,model)
    return {'action-brief-'+chapter['id']+'.txt':_chapter_brief_text(chapter,sources) for chapter in chapters}


def breakable(url):
    """A web address that wraps after a slash or before a '#', never at a hyphen inside a word such as
    'paths-to-action', so a reader copying it by hand cannot take a line break for part of the address. Hyphenated
    pieces up to 32 letters stay whole; a longer piece may still wrap, so a phone never scrolls sideways. The text is
    unchanged: <wbr> and the spans add no characters."""
    pieces=[p for p in re.split(r'(?<=/)|(?=#)',url) if p]
    return '<span class="bs-url">'+'<wbr>'.join('<span class="bs-nw">'+escape(p)+'</span>' if '-' in p and len(p)<=32 else escape(p) for p in pieces)+'</span>'


def _source_cells(line, sources):
    """A source line of the brief split into its parts, when it is exactly one source's title, publisher, address and
    dates as the brief writes them; None otherwise (the line is then shown as written)."""
    for source in sources.values():
        lead=source['title']+' | '+source['publisher']+' | '+source['url']+' | '
        if line.startswith(lead):
            return source,line[len(lead):].split(' | ')
    return None


def brief_sheet(chapter, sources):
    """The printable sheet for one public chapter: the lines of its plain-text brief (_chapter_brief_text, unchanged),
    in order, each element marked data-line, set as HTML. The sheet reads the text itself, so it can never say anything
    the download does not; the build stops if a line would be lost or added.

    The plate (original art, aria-hidden) sits under SOMETHING YOU CAN PREPARE, before the deliverable sentence. Section
    headings are stored in title case and set in capitals by CSS (data-case="upper"), so screen readers read words.
    After the brief, outside it: the download, the way back and one note. No form or control of any kind, and no Nation
    example, quotation, name or image, so a printed copy carries nothing that concerns a people.
    """
    e=escape;cid=chapter['id'];text=_chapter_brief_text(chapter,sources)
    blocks,current=[],[]
    for line in text.split('\n'):
        if line:current.append(line)
        elif current:blocks.append(current);current=[]
    if current:blocks.append(current)
    head=blocks[0]
    if len(head)!=3 or head[1]!=chapter['title'] or not head[2].startswith(SITE+'/'):
        raise ValueError('pathways: the brief header changed; update brief_sheet()')
    shown=list(head)
    # The title's italic face is fetched from the first lines of the body, beside the stylesheet, so it is usually set
    # before first paint; until it arrives nations.css holds the title in a width-matched Georgia Italic, so a late
    # swap rarely changes its line count and the sheet stays where it is.
    out=['<link rel="preload" as="font" type="font/woff2" href="'+SHEET_TITLE_FONT+'" crossorigin>',
         '<div class="brief-page">','<article class="brief-sheet" aria-labelledby="bs-title">','<header class="bs-head">',
         '<p class="eyebrow bs-mast" data-line>'+e(head[0])+'</p>','<h1 class="page-h bs-title" id="bs-title" data-line>'+e(head[1])+'</h1>',
         '<p class="bs-guide" data-line><a href="'+e(head[2][len(SITE):],quote=True)+'">'+breakable(head[2])+'</a></p>']
    in_head,sectioned=True,False
    for block in blocks[1:]:
        if all(line.endswith(': '+BLANK) for line in block):
            if in_head:out.append('</header>');in_head=False
            out.append('<ol class="bs-fields">')
            out.extend('<li data-line><span class="bs-label">'+e(line[:-len(BLANK)-1])+'</span><span class="bs-rule"><span class="sr-only">Blank.</span></span></li>' for line in block)
            out.append('</ol>');shown+=block;continue
        if re.fullmatch(r'[A-Z][A-Z ]+',block[0]):
            if in_head:out.append('</header>');in_head=False
            heading,body=block[0],block[1:]
            if heading.title().upper()!=heading:raise ValueError('pathways: a brief heading must survive title case')
            out.append('<section class="bs-sec"><h2 data-line data-case="upper">'+e(heading.title())+'</h2>');shown.append(heading)
            verify=[re.fullmatch(r'(\d+)\. (.+)',line) for line in body]
            cells=[_source_cells(line,sources) for line in body]
            if body and all(verify):
                out.append('<ol class="bs-verify">'+''.join('<li data-line><span class="bs-n">'+m.group(1)+'.</span> '+e(m.group(2))+'</li>' for m in verify)+'</ol>')
            elif body and all(cells):
                out.append('<ul class="bs-sources">')
                for source,dates in cells:
                    row=['<span class="bs-src-title">'+e(source['title'])+'</span>',
                         '<span class="bs-sep"> | </span><span class="bs-src-publisher">'+e(source['publisher'])+'</span>',
                         '<span class="bs-sep"> | </span><a class="bs-src-url" href="'+e(address(source['url']),quote=True)+'" target="_blank" rel="noopener noreferrer">'+breakable(source['url'])+'</a>']
                    for n,date in enumerate(dates):
                        row.append('<span class="bs-sep'+(' bs-sep-on' if n else '')+'"> | </span><span class="bs-src-date">'+e(date)+'</span>')
                    out.append('<li data-line>'+''.join(row)+'</li>')
                out.append('</ul>')
            else:
                for line in body:
                    if line==chapter['deliverable']:
                        if chapter.get('plate'):out.append(A.plate(chapter['plate']))
                        out.append('<p class="pw-plate-caption" data-line>'+e(line)+'</p>')
                    else:out.append('<p class="'+('bs-reflect' if heading=='REFLECTION' else 'bs-text')+'" data-line>'+e(line)+'</p>')
            out.append('</section>');shown+=body;sectioned=True;continue
        if in_head:
            out.append('<div class="bs-bounds">'+''.join('<p data-line>'+e(line)+'</p>' for line in block)+'</div>')
        elif sectioned:
            out.append('<footer class="bs-close">'+''.join('<p data-line>'+e(line)+'</p>' for line in block)+A.credit(cls='zth-credit bs-credit')+'</footer>')
        else:raise ValueError('pathways: unexpected block in the brief; update brief_sheet()')
        shown+=block
    if in_head:raise ValueError('pathways: the brief has no fields')
    if shown!=[line for line in text.split('\n') if line]:
        raise ValueError('pathways: the printable sheet must carry every line of the brief, in order')
    out+=['</article>','<div class="bs-after">',
          # The accessible name starts with the visible words (WCAG 2.5.3), then names the pathway.
          '<a class="pw-chapter-download" href="/static/nations/action-brief-'+e(cid,quote=True)+'.txt" download aria-label="'+e(SHEET_DOWNLOAD+': '+chapter['title'],quote=True)+'">'+SHEET_DOWNLOAD+' ↗</a>',
          '<a class="bs-back" href="/nations/paths-to-action#pw-'+e(cid,quote=True)+'">Back To This Pathway ↑</a>',
          '<p class="bs-note">'+e(SHEET_NOTE)+'</p>','</div>','</div>']
    return '\n'.join(out)


def brief_sheets(root, model):
    """(chapter id, title, sheet body) for every public chapter, in guide order. A held chapter has no sheet."""
    _,chapters,sources=load(root,model)
    return [(c['id'],c['title'],brief_sheet(c,sources)) for c in chapters]
