"""Release/edition context survives rendering and story changes without becoming markup.

The real renderer and enhancement script run against fictional publisher records. All
browser traffic is served locally or aborted; no provider playback is implied.
"""
import copy
from urllib.parse import urlsplit

import pytest

from theater_acceptance_v1_helpers import DOM, ROOT, fictional_catalog, fixture_build


@pytest.fixture
def edition_catalog(fictional_catalog):
    first = fictional_catalog['films'][0]
    first.update(title='Fictional Broadcast', year=2016, youtube_id=None,
                 viewing='official-page',
                 year_scope='Original broadcast February 16, 2016. A premiere date is unverified. '
                            'Selected upload March 12, 2023.')
    unknown = copy.deepcopy(first)
    unknown.update(id='fixture-unknown', title='Fictional Unresolved Year', year=None,
                   year_scope='Original year unresolved; selected upload in 2024. '
                              '<img src=x onerror="window.editionInjected=true"> '
                              '<script>window.editionInjected=true</script>')
    missing = copy.deepcopy(first)
    missing.update(id='fixture-no-notes', title='Fictional Missing Notes')
    missing.pop('year_scope')
    null = copy.deepcopy(missing)
    null.update(id='fixture-null-notes', title='Fictional Null Notes', year_scope=None)
    blank = copy.deepcopy(missing)
    blank.update(id='fixture-blank-notes', title='Fictional Blank Notes', year_scope='   ')
    fictional_catalog['films'] = [first, unknown, missing, null, blank]
    return fictional_catalog


def rendered(tmp_path, data):
    result = fixture_build(tmp_path, data)
    assert result.returncode == 0, result.stdout + result.stderr
    return (tmp_path / 'theater.html').read_text(encoding='utf-8')


def test_release_notes_are_literal_and_missing_notes_have_no_card_label(tmp_path, edition_catalog):
    text = rendered(tmp_path, edition_catalog)
    dom = DOM(text)
    note, = dom.by_id('theaterYearScope')
    assert note.text == edition_catalog['films'][0]['year_scope']
    row, = dom.by_id('theaterYearScopeRow')
    assert 'hidden' not in row.attrs
    for film in edition_catalog['films']:
        card, = dom.by_id('film-' + film['id'])
        assert card.attrs.get('data-year') == (str(film['year']) if film['year'] else None)
        notes = [el for el in card.descendants()
                 if 'th-film-year-scope' in el.attrs.get('class', '').split()]
        if film.get('year_scope', '') and film['year_scope'].strip():
            assert len(notes) == 1
            assert film['year_scope'] in notes[0].text
            assert not any(el.tag in {'img', 'script'} for el in notes[0].descendants())
        else:
            assert notes == []
            assert 'Release And Edition Notes' not in card.text
    assert '&lt;img' in text and '&lt;script&gt;' in text


def test_initial_absent_notes_hide_the_entire_selected_label(tmp_path, edition_catalog):
    edition_catalog['featured'] = 'fixture-no-notes'
    dom = DOM(rendered(tmp_path, edition_catalog))
    row, = dom.by_id('theaterYearScopeRow')
    value, = dom.by_id('theaterYearScope')
    assert 'hidden' in row.attrs and not value.text


@pytest.mark.parametrize('bad', [123, {'text': 'not plain text'}])
def test_release_notes_reject_structured_values_before_publication(tmp_path, edition_catalog, bad):
    edition_catalog['films'][0]['year_scope'] = bad
    result = fixture_build(tmp_path, edition_catalog)
    assert result.returncode != 0
    assert not (tmp_path / 'theater.html').exists()


@pytest.mark.parametrize('width', [1440, 390, 320])
def test_selected_notes_follow_story_and_clear_on_absence(tmp_path, edition_catalog, width):
    api = pytest.importorskip('playwright.sync_api')
    content = rendered(tmp_path, edition_catalog)
    missing_local = []
    off_site = []

    def serve(route):
        url = route.request.url
        if not url.startswith('https://zotheos.org/'):
            off_site.append(url)
            return route.abort()
        path = urlsplit(url).path
        if path == '/theater':
            return route.fulfill(status=200, body=content,
                                 content_type='text/html; charset=utf-8')
        file = (ROOT / path.lstrip('/')).resolve()
        if file.is_file() and ROOT.resolve() in file.parents:
            mime = {'.css': 'text/css', '.js': 'application/javascript',
                    '.woff2': 'font/woff2', '.png': 'image/png',
                    '.svg': 'image/svg+xml', '.ico': 'image/x-icon'}.get(file.suffix,
                                                                            'application/octet-stream')
            return route.fulfill(status=200, body=file.read_bytes(), content_type=mime)
        missing_local.append(path)
        return route.fulfill(status=404, body='')

    with api.sync_playwright() as p:
        browser = p.chromium.launch(channel='chrome', args=['--mute-audio'])
        context = browser.new_context(viewport={'width': width, 'height': 900},
                                      reduced_motion='reduce')
        context.route('**/*', serve)
        page = context.new_page()
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.add_init_script("document.addEventListener('securitypolicyviolation', "
                             "function(e){ window.editionCspViolation = e.violatedDirective; });")
        page.goto('https://zotheos.org/theater', wait_until='load')
        page.evaluate('document.fonts.ready')
        value = page.locator('#theaterYearScope')
        row = page.locator('#theaterYearScopeRow')
        assert value.text_content() == edition_catalog['films'][0]['year_scope']
        assert row.is_visible()
        for film in edition_catalog['films'][1:] + edition_catalog['films'][:1]:
            page.locator('[data-theater-film="' + film['id'] + '"] [data-theater-select]').click()
            page.wait_for_function('(title) => document.getElementById("theaterTitle").textContent === title',
                                   arg=film['title'])
            expected = (film.get('year_scope') or '').strip()
            assert value.text_content() == expected
            assert row.is_hidden() == (not expected)
            assert value.locator('img, script').count() == 0
            if film['year'] is None:
                assert page.locator('#theaterYearRow').is_hidden()
                assert row.is_visible(), 'An unresolved year still has meaningful edition context'
            else:
                assert page.locator('#theaterYear').text_content() == str(film['year'])
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert page.evaluate('window.editionInjected === undefined')
        assert not page.evaluate('window.editionCspViolation || null')
        browser.close()
    assert not missing_local and not errors
    assert not off_site, 'Source-only fictional records must create no provider request'
