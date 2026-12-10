"""Real renderer, real browser and isolated files for the private preparation tool.

No full site build, remote source, actual submission, source verification or physical
mobile device is involved. Browser contexts have no account or production credentials.
"""
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from urllib.parse import urlsplit, unquote

import pytest

REPO = Path(os.environ.get('ZOTHEOS_TEST_REPO', Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(REPO / 'tools'))
sys.path.insert(0, str(REPO / 'tools/tests'))
import nations_action_brief as AB
import nations_build as B
import csp_sync as CSP
from test_indigenous_pathways import fixture_catalogue, fixture_model

KEY = AB.STORAGE_KEY
TYPES = {'.html':'text/html; charset=utf-8', '.css':'text/css; charset=utf-8', '.woff2':'font/woff2', '.js':'text/javascript; charset=utf-8', '.png':'image/png', '.ico':'image/x-icon', '.txt':'text/plain; charset=utf-8', '.svg':'image/svg+xml'}


@pytest.fixture(scope='module')
def site(tmp_path_factory):
    """Only two real-frame pages and their CSS, written to an isolated test output."""
    output = tmp_path_factory.mktemp('action-brief-fixture')
    builder = B.Builder(str(REPO))
    for name, partial in [('bootstrap','bootstrap.js'),('appearance','appearance.js'),('fonts_brand','fonts-brand.css'),('fonts_names','fonts-names.css')]:
        setattr(builder, name, builder.part(partial))
    builder.css_name = 'action-brief-fixture.css'
    builder.fonts_line = 'Self-hosted site reading faces.'
    builder.check_line = 'Existing profile source clocks are separate from reader-entered notes.'
    import appearance_assets as AA
    hashes = ' '.join(B.b64hash(value) for value in [builder.bootstrap, builder.appearance, B.rd(str(REPO / AA.EFFECTS))])
    builder.page_policy = B.POLICY.format(scripts=hashes, connect="'none'")
    builder.hub_policy = builder.page_policy
    html = builder.action_brief()
    B.wr(str(output / 'nations/action-brief.html'), html)
    B.wr(str(output / 'nations/about.html'), builder.page('about','/nations/about','Fixture','Fixture page','<h1>Fixture</h1>'))
    B.wr(str(output / 'static/nations' / builder.css_name), builder.css())
    shutil.copytree(REPO / 'static/appearance', output / 'static/appearance')
    shutil.copy2(REPO / 'vercel.json', output / 'vercel.json')
    builder.write_vercel(str(output))
    return {'root':output, 'builder':builder, 'html':html, 'headers':json.loads((output/'vercel.json').read_text(encoding='utf8'))['headers']}


def policies(site, path):
    return [h['value'] for rule in site['headers'] if re.fullmatch(rule['source'], path) for h in rule['headers'] if h['key'].lower() == 'content-security-policy']


def test_route_is_reserved_sitemap_linked_and_csp_is_separate(site):
    import nations_lib as L
    assert 'action-brief' in L.RESERVED_IDS
    assert ('action-brief','Action Brief Builder') in B.SUPPORT
    assert policies(site,'/nations/action-brief') == [site['builder'].action_brief_policy]
    assert policies(site,'/nations/action-brief.html') == [site['builder'].action_brief_policy]
    for path in ['/nations/about','/nations/about.html','/nations/brief/land-and-water','/nations/example-profile','/nations/action-brief-other']:
        assert policies(site,path) == [site['builder'].page_policy]
    assert set(CSP.page_hashes(site['html'],str(site['root']))) != set(CSP.page_hashes((site['root']/'nations/about.html').read_text(encoding='utf8'),str(site['root'])))
    for policy in policies(site,'/nations/action-brief'):
        assert "connect-src 'none'" in policy and "form-action 'none'" in policy and "frame-src 'none'" in policy
        script = re.search(r'script-src ([^;]+)',policy).group(1)
        assert all(re.fullmatch(r"'sha256-[A-Za-z0-9+/=]+'", token) for token in script.split())
    result = subprocess.run([sys.executable,str(REPO/'tools/csp_sync.py'),'--root',str(site['root']),'--check'],capture_output=True,text=True,encoding='utf8')
    assert result.returncode == 0, result.stdout + result.stderr
    # The actual sitemap writer includes the route once; no full site generation.
    (site['root']/'sitemap.xml').write_text('<urlset>\n</urlset>\n',encoding='utf8')
    site['builder'].write_sitemap(str(site['root']), {'nations/action-brief.html':site['html']})
    assert (site['root']/'sitemap.xml').read_text(encoding='utf8').count('<loc>https://zotheos.org/nations/action-brief</loc>') == 1


def test_markup_has_no_submission_and_fallback_matches_public_templates(site):
    from bs4 import BeautifulSoup
    doc = BeautifulSoup(site['html'],'html.parser')
    assert not doc.select('form, iframe, input[name], textarea[name]')
    assert all(button.get('type') == 'button' for button in doc.select('button'))
    templates = AB.public_templates(str(REPO),site['builder'].m)
    assert len(templates) == 10
    assert [option.get('value') for option in doc.select('#ab-template option')][1:] == [t['id'] for t in templates]
    assert [link['href'] for link in doc.select('.ab-fallback li a')] == ['/nations/brief/'+t['id'] for t in templates]
    guide = __import__('nations_pathways').render(str(REPO),site['builder'].m)
    assert guide.count('href="/nations/action-brief"') == 1
    assert all(guide.count('href="/nations/action-brief?path='+t['id']+'"') == 1 for t in templates)
    assert 'ZOTHEOS does not send this brief to a server.' in doc.get_text()
    assert doc.select_one('#ab-workspace').has_attr('hidden')
    assert doc.select_one('noscript')


def test_public_config_escapes_script_closers_and_holds(tmp_path):
    danger = '</script><img src=x onerror=alert(1)> & \u2028'
    serialized = AB.script_json({'title':danger})
    assert '<' not in serialized and '>' not in serialized and '&' not in serialized
    assert json.loads(serialized)['title'] == danger
    data, model = fixture_catalogue(), fixture_model()
    data['sources'][0]['nation'] = 'fixture-nation'
    model.by_id.clear()
    dest=tmp_path/'data/nations/pathways.json';dest.parent.mkdir(parents=True)
    dest.write_text(json.dumps(data),encoding='utf8')
    assert [row['id'] for row in AB.public_templates(str(tmp_path),model)] == ['language-and-culture']


@pytest.fixture(scope='module')
def chrome():
    api = pytest.importorskip('playwright.sync_api')
    with api.sync_playwright() as p:
        try:
            browser = p.chromium.launch(channel='chrome',args=['--mute-audio'])
        except Exception as error:
            pytest.skip('Chrome is unavailable: '+str(error))
        yield browser
        browser.close()


@pytest.fixture
def web(chrome,site):
    context = chrome.new_context(viewport={'width':1440,'height':900},reduced_motion='reduce',accept_downloads=True)
    requests, offsite, missing, errors, violations = [],[],[],[],[]
    rules=[(re.compile('^'+rule['source']+'$'),{h['key']:h['value'] for h in rule['headers']}) for rule in site['headers']]
    def serve(route):
        request=route.request;parsed=urlsplit(request.url)
        requests.append((request.url,request.method,request.post_data))
        if parsed.scheme!='https' or parsed.netloc!='zotheos.org':
            offsite.append(request.url);return route.abort()
        rel=unquote(parsed.path).lstrip('/')
        for base in [site['root'],REPO]:
            for candidate in [rel,rel+'.html']:
                dest=(base/candidate).resolve()
                if base.resolve() not in dest.parents or not dest.is_file():continue
                headers={}
                for rx,values in rules:
                    if rx.fullmatch(parsed.path):headers.update(values)
                headers['content-type']=TYPES.get(dest.suffix,'application/octet-stream')
                return route.fulfill(status=200,body=dest.read_bytes(),headers=headers)
        missing.append(parsed.path);return route.fulfill(status=404,body='')
    context.route('**/*',serve)
    page=context.new_page()
    page.on('pageerror',lambda error:errors.append(str(error)))
    page.on('console',lambda message:violations.append(message.text) if 'Content Security Policy' in message.text or 'violates the following' in message.text else None)
    page.goto('https://zotheos.org/nations/action-brief',wait_until='load')
    page.evaluate('document.fonts.ready.then(() => true)')
    yield {'page':page,'context':context,'requests':requests,'offsite':offsite,'missing':missing,'errors':errors,'violations':violations}
    context.close()
    assert not offsite and not missing and not errors and not violations, {'offsite':offsite,'missing':missing,'errors':errors,'violations':violations}
    assert all(method=='GET' and data is None for _,method,data in requests)


def storage(page):
    return page.evaluate('(key) => localStorage.getItem(key)',KEY)


def feedback(page):
    return '\n'.join(page.locator('#ab-status,#ab-device-feedback,#ab-export-feedback').all_text_contents())


def test_edit_live_preview_known_query_and_no_automatic_persistence(web):
    page=web['page']
    assert page.locator('#ab-workspace').is_visible()
    assert storage(page) is None
    text='Hāloa & español <img src="https://never.example/pixel" onerror="window.bad=1">'
    page.locator('#ab-issue').fill(text)
    page.locator('#ab-decision').fill('Prepare one clear, bounded request.')
    assert text in page.locator('#ab-preview-content').inner_text()
    assert page.locator('#ab-preview-content img, #ab-preview-content script').count()==0
    assert page.evaluate('window.bad || null') is None
    assert storage(page) is None
    page.locator('#ab-template').select_option('land-and-water')
    assert page.locator('#ab-issue').input_value()==text
    assert page.locator('#ab-template-context').is_visible()
    page.reload(wait_until='load')
    assert page.locator('#ab-issue').input_value()==''
    page.goto('https://zotheos.org/nations/action-brief?path=representation-and-power&issue=private-sentinel#decision=ignored',wait_until='load')
    assert page.locator('#ab-template').input_value()=='representation-and-power'
    assert page.locator('#ab-issue').input_value()==''
    page.goto('https://zotheos.org/nations/action-brief?path=unknown-private-sentinel',wait_until='load')
    assert page.locator('#ab-template').input_value()==''
    assert storage(page) is None
    # Only the given public location and ordinary self-hosted assets were requested, never typed draft data.
    assert all(text not in url for url,_,_ in web['requests'])


def test_manual_save_load_remove_and_other_storage_is_untouched(web):
    page=web['page']
    page.evaluate("localStorage.setItem('unrelated-key','keep');localStorage.setItem('zth-theme','codex')")
    page.locator('#ab-issue').fill('First saved draft: Hāloa')
    page.locator('#ab-save').click()
    saved=json.loads(storage(page));assert saved['fields']['issue']=='First saved draft: Hāloa'
    page.locator('#ab-issue').fill('Unsaved changes')
    assert json.loads(storage(page))['fields']['issue']=='First saved draft: Hāloa'
    page.reload(wait_until='load')
    assert page.locator('#ab-issue').input_value()==''
    page.locator('#ab-load').click()
    assert page.locator('#ab-issue').input_value()=='First saved draft: Hāloa'
    page.locator('#ab-remove').click()
    assert storage(page) is None
    assert page.locator('#ab-issue').input_value()=='First saved draft: Hāloa'
    assert page.evaluate("localStorage.getItem('unrelated-key')")=='keep'
    assert page.evaluate("localStorage.getItem('zth-theme')")=='codex'


@pytest.mark.parametrize('bad',['{broken',json.dumps({'version':2}), 'x'*24001],ids=['broken-json','version','oversized'])
def test_corrupt_oversized_or_other_version_does_not_replace_editor(web,bad):
    page=web['page'];page.locator('#ab-issue').fill('Keep current editor')
    page.evaluate('([key,value]) => localStorage.setItem(key,value)',[KEY,bad])
    page.locator('#ab-load').click()
    assert page.locator('#ab-issue').input_value()=='Keep current editor'
    assert 'unsupported, damaged or oversized' in feedback(page)


def test_storage_disabled_quota_and_length_checks_are_recoverable(web):
    page=web['page'];page.locator('#ab-issue').fill('Keep this writing')
    page.evaluate("Object.defineProperty(Storage.prototype,'setItem',{value(){throw new DOMException('quota','QuotaExceededError')}})")
    page.locator('#ab-save').click();assert 'could not save' in feedback(page)
    page.evaluate("Object.defineProperty(Storage.prototype,'getItem',{value(){throw new DOMException('disabled','SecurityError')}})")
    page.locator('#ab-load').click();assert 'does not allow access' in feedback(page)
    page.evaluate("Object.defineProperty(Storage.prototype,'removeItem',{value(){throw new DOMException('disabled','SecurityError')}})")
    page.locator('#ab-remove').click();assert 'could not clear' in feedback(page)
    assert page.locator('#ab-issue').input_value()=='Keep this writing'


@pytest.mark.parametrize('address',['javascript:alert(1)','http://example.test/','https://name:secret@example.test/','https://@example.test/','https://example.test:8443/','https://example.test/ bad','https://example.test/\\other'])
def test_unsafe_source_address_rejected_and_never_mounted(web,address):
    page=web['page'];page.locator('#ab-source-1-url').fill(address)
    assert page.locator('#ab-source-1-url').get_attribute('aria-invalid')=='true'
    assert page.locator('#ab-source-1-error').is_visible()
    page.locator('#ab-save').click();assert storage(page) is None
    assert 'Check the marked field' in feedback(page)
    assert page.locator('#ab-preview a,#ab-preview img,#ab-preview iframe').count()==0


def test_saved_value_validation_is_transactional(web):
    page=web['page'];page.locator('#ab-issue').fill('Saved');page.locator('#ab-save').click()
    original=json.loads(storage(page));page.locator('#ab-issue').fill('Keep editor')
    bad_cases=[]
    import copy
    for key,value in [('issue','x'*601),('issue','bad\x00control')]:
        bad=copy.deepcopy(original);bad['fields'][key]=value;bad_cases.append(bad)
    for field,value in [('url','javascript:alert(1)'),('date','2026-02-31')]:
        bad=copy.deepcopy(original);bad['sources'][0][field]=value;bad_cases.append(bad)
    bad=copy.deepcopy(original);bad['template']='not-public';bad_cases.append(bad)
    bad=copy.deepcopy(original);bad['sources'].append({});bad_cases.append(bad)
    for record in bad_cases:
        page.evaluate('([key,value]) => localStorage.setItem(key,value)',[KEY,json.dumps(record)])
        page.locator('#ab-load').click()
        assert page.locator('#ab-issue').input_value()=='Keep editor'
        assert 'unsupported, damaged or oversized' in feedback(page)


def test_txt_is_plain_utf8_preserves_unicode_and_does_not_save(web):
    page=web['page'];text='Hāloa / Español / ᎣᏏᏲ / <script>literal & text</script>'
    page.locator('#ab-issue').fill(text)
    page.locator('#ab-source-1-title').fill('Exact reference, page 3')
    page.locator('#ab-source-1-url').fill('https://publisher.example.test/a?b=1&c=2')
    page.locator('#ab-source-1-date').fill('2026-12-01')
    with page.expect_download() as event:page.locator('#ab-download').click()
    download=event.value
    assert download.suggested_filename=='zotheos-action-brief.txt'
    content=Path(download.path()).read_bytes().decode('utf8')
    assert text in content and 'https://publisher.example.test/a?b=1&c=2' in content
    assert 'Date read: 2026-12-01 (YYYY-MM-DD)' in content
    assert 'Not submitted.' in content and not content.startswith('<')
    assert storage(page) is None
    assert page.locator('#ab-preview a').count()==0


@pytest.mark.parametrize('width',[1440,390,320])
def test_keyboard_targets_and_narrow_layout(web,width):
    page=web['page'];page.set_viewport_size({'width':width,'height':844})
    page.locator('#ab-template').focus();page.keyboard.press('Tab')
    assert page.locator('#ab-issue').evaluate('(el) => el === document.activeElement')
    page.locator('#ab-issue').fill('One issue '+('longword'*30))
    page.locator('#ab-source-1-url').fill('https://publisher.example.test/'+('longpath'*60))
    page.locator('#ab-template').select_option('representation-and-power')
    assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth')
    sizes=page.locator('#ab-workspace input,#ab-workspace textarea,#ab-workspace select,#ab-workspace button,.ab-jump a,.ab-preview-return a').evaluate_all('(els) => els.map(el=>({id:el.id,h:el.getBoundingClientRect().height,w:el.getBoundingClientRect().width}))')
    assert all(size['h']>=44 and size['w']>=44 for size in sizes),sizes
    page.locator('.ab-jump a[href="#ab-preview"]').click()
    assert page.locator('#ab-preview').evaluate('(el) => el === document.activeElement')
    assert page.locator('#ab-preview').bounding_box()['y']>=72
    page.locator('.ab-preview-return a').click()
    assert page.locator('#ab-editor').evaluate('(el) => el === document.activeElement')


def test_print_is_brief_only_readable_on_letter_and_a4(web):
    pypdf=pytest.importorskip('pypdf');page=web['page']
    sample={'issue':'A public river access question.', 'decision':'Choose who should review the current published process.', 'body':'The relevant public institution, to be confirmed.', 'authority':'Exact authority remains to be verified against current published rules.', 'nextstep':'Read the original process and prepare three questions.', 'unknowns':'Eligibility, the next verified date and the responsible office remain open.', 'reviewer':'A qualified local process adviser.', 'permissions':'Exclude personal and protected community material. Ask before sharing.', 'verifydate':'2027-01-15'}
    for key,value in sample.items():page.locator('#ab-'+key).fill(value)
    for i in [1,2,3]:
        page.locator(f'#ab-source-{i}-title').fill(f'Fictional source note {i}, page 3')
        page.locator(f'#ab-source-{i}-url').fill(f'https://publisher.example.test/reference-{i}')
        page.locator(f'#ab-source-{i}-date').fill('2026-12-01')
        page.locator(f'#ab-source-{i}-note').fill('A preparation reference only. The institution and its current process need checking.')
    page.evaluate('() => { window.__printCalls=0; window.print=()=>{window.__printCalls+=1}; }')
    page.locator('#ab-print').click();assert page.evaluate('window.__printCalls')==1
    page.emulate_media(media='print')
    assert not page.locator('#ab-editor').is_visible() and page.locator('#ab-preview').is_visible()
    assert not page.locator('.nh').is_visible() and not page.locator('.ft').is_visible()
    for paper in ['A4','Letter']:
        raw=page.pdf(format=paper,print_background=False)
        pdf=pypdf.PdfReader(io.BytesIO(raw));text='\n'.join(p.extract_text() for p in pdf.pages)
        assert 1<=len(pdf.pages)<=2,(paper,len(pdf.pages))
        assert sample['issue'] in text and sample['nextstep'] in text
        assert 'Save On This Device' not in text and 'Founded by' not in text



@pytest.mark.parametrize('paper', ['A4', 'Letter'])
def test_print_backgrounds_leave_all_page_corners_white(web, paper):
    """A dark screen theme must not spend ink on PDF margins with backgrounds enabled."""
    fitz = pytest.importorskip('fitz')
    page = web['page']
    page.evaluate("document.documentElement.setAttribute('data-theme','maya')")
    assert page.evaluate('getComputedStyle(document.documentElement).colorScheme') == 'dark'
    page.locator('#ab-issue').fill('A reader-prepared draft with white print margins.')
    page.emulate_media(media='print')
    raw = page.pdf(format=paper, print_background=True)
    with fitz.open(stream=raw, filetype='pdf') as pdf:
        assert 1 <= len(pdf) <= 2
        for number, sheet in enumerate(pdf):
            width, height = sheet.rect.width, sheet.rect.height
            corners = {
                'top-left': fitz.Rect(0, 0, 12, 12),
                'top-right': fitz.Rect(width - 12, 0, width, 12),
                'bottom-left': fitz.Rect(0, height - 12, 12, height),
                'bottom-right': fitz.Rect(width - 12, height - 12, width, height),
            }
            for name, corner in corners.items():
                pixels = sheet.get_pixmap(matrix=fitz.Matrix(1, 1), clip=corner,
                                         colorspace=fitz.csRGB, alpha=False)
                assert set(pixels.samples) == {255}, (paper, number + 1, name,
                                                     pixels.pixel(0, 0))


def test_nojs_uses_existing_blank_sheets(chrome,site):
    context=chrome.new_context(java_script_enabled=False)
    def serve(route):
        parsed=urlsplit(route.request.url)
        if parsed.netloc!='zotheos.org':return route.abort()
        rel=parsed.path.lstrip('/')
        for base in [site['root'],REPO]:
            for candidate in [rel,rel+'.html']:
                dest=(base/candidate).resolve()
                if dest.is_file() and base.resolve() in dest.parents:
                    return route.fulfill(status=200,body=dest.read_bytes(),content_type=TYPES.get(dest.suffix,'application/octet-stream'))
        return route.fulfill(status=404,body='')
    context.route('**/*',serve)
    page=context.new_page();page.goto('https://zotheos.org/nations/action-brief')
    assert not page.locator('#ab-workspace').is_visible()
    assert page.locator('.ab-nojs').is_visible()
    page.locator('.ab-fallback summary').click()
    assert page.locator('.ab-fallback li a').count()==10
    context.close()
