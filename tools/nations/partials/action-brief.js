/* Action Brief: reader text is never markup, a URL destination or a network payload.
   Storage is touched only by the three explicit device-copy buttons. */
(function () {
  'use strict';
  const root = document.getElementById('ab-workspace');
  if (!root) return;
  const byId = id => document.getElementById(id);
  const KEY = 'zotheos_action_brief_v1';
  const MAX_STORED = 24000;
  const limits = {issue:600, decision:600, body:300, authority:900, nextstep:600, unknowns:900, reviewer:250, permissions:700, verifydate:10};
  const labels = {issue:'One issue or question', decision:'The decision you want', body:'Responsible body or institution', authority:'Authority and its evidence', nextstep:'One next step you choose', unknowns:'What remains unknown or disputed', reviewer:'The review you need', permissions:'Permission and privacy questions', verifydate:'Next date to verify requirements'};
  const sourceLimits = {title:200, url:1200, date:10, note:450};
  let templates;
  try {
    const config = JSON.parse(byId('ab-config').textContent);
    if (config.version !== 1 || !Array.isArray(config.templates)) return;
    templates = new Map(config.templates.map(t => [t.id, t]));
  } catch (_) { return; }
  const fields = Object.fromEntries(Object.keys(limits).map(key => [key, byId('ab-' + key)]));
  const sources = [1,2,3].map(number => Object.fromEntries(Object.keys(sourceLimits).map(key => [key, byId('ab-source-' + number + '-' + key)])));
  const template = byId('ab-template');
  const status = message => {
    const active = document.activeElement;
    const target = active && active.closest('.ab-storage') ? 'ab-device-feedback' : active && active.closest('.ab-export') ? 'ab-export-feedback' : 'ab-status';
    byId(target).textContent = message;
  };
  const cleanString = (value, limit) => typeof value === 'string' && value.length <= limit && !/[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f]/.test(value);
  const exactKeys = (object, keys) => object !== null && typeof object === 'object' && !Array.isArray(object) && Object.keys(object).sort().join('|') === [...keys].sort().join('|');
  const validDate = value => {
    if (!value) return true;
    if (!/^\d{4}-\d{2}-\d{2}$/.test(value) || value.slice(0,4) === '0000') return false;
    const parsed = new Date(value + 'T00:00:00Z');
    return Number.isFinite(parsed.getTime()) && parsed.toISOString().slice(0,10) === value;
  };
  const validURL = value => {
    if (!value) return true;
    if (!/^https:\/\//i.test(value) || /[\s\\<>"'\u0000-\u001f\u007f]/.test(value)) return false;
    try {
      const address = new URL(value);
      return address.protocol === 'https:' && !!address.hostname && !address.username && !address.password && (!address.port || address.port === '443') && !/^https:\/\/[^/?#]*@/i.test(value);
    } catch (_) { return false; }
  };
  const today = () => new Date().toISOString().slice(0,10);
  const validReadDate = value => validDate(value) && (!value || value <= today());
  sources.forEach(row => { row.date.max = today(); });

  function read() {
    return {version:1, template:template.value, fields:Object.fromEntries(Object.entries(fields).map(([key, el]) => [key, el.value])), sources:sources.map(row => Object.fromEntries(Object.entries(row).map(([key, el]) => [key, el.value])))};
  }
  function validRecord(record) {
    if (!exactKeys(record, ['version','template','fields','sources']) || record.version !== 1 || typeof record.template !== 'string' || (record.template !== '' && !templates.has(record.template))) return false;
    if (!exactKeys(record.fields, Object.keys(limits)) || !Object.entries(limits).every(([key, limit]) => cleanString(record.fields[key], limit))) return false;
    if (!validDate(record.fields.verifydate) || !Array.isArray(record.sources) || record.sources.length !== 3) return false;
    return record.sources.every(row => exactKeys(row, Object.keys(sourceLimits)) && Object.entries(sourceLimits).every(([key, limit]) => cleanString(row[key], limit)) && validURL(row.url) && validReadDate(row.date));
  }
  function node(tag, text, cls) {
    const el = document.createElement(tag);
    if (cls) el.className = cls;
    el.textContent = text;
    return el;
  }
  const shown = value => value.trim() || 'Not yet recorded';
  function dateText(value) { return value ? value + ' (YYYY-MM-DD)' : 'Not yet recorded'; }

  function validation() {
    let first = null;
    Object.entries(fields).forEach(([key, el]) => {
      const okay = cleanString(el.value, limits[key]) && (key !== 'verifydate' || (validDate(el.value) && !el.validity.badInput));
      el.setCustomValidity(okay ? '' : 'Check this field and its length or date.');
      if (okay) el.removeAttribute('aria-invalid'); else { el.setAttribute('aria-invalid','true'); first = first || el; }
    });
    sources.forEach((row, index) => {
      Object.entries(row).forEach(([key, el]) => {
        const okay = cleanString(el.value, sourceLimits[key]) && (key !== 'url' || validURL(el.value)) && (key !== 'date' || (validReadDate(el.value) && !el.validity.badInput));
        const message = key === 'url' ? 'Use a complete HTTPS address without credentials, spaces or an alternate port. It will stay plain text.' : key === 'date' ? 'Use a real date you read the source, no later than today.' : 'This field is too long or contains unsupported control characters.';
        el.setCustomValidity(okay ? '' : message);
        if (okay) el.removeAttribute('aria-invalid'); else { el.setAttribute('aria-invalid','true'); first = first || el; }
        if (key === 'url') {
          const error = byId('ab-source-' + (index+1) + '-error');
          error.textContent = okay ? '' : message;
          error.hidden = okay;
        }
      });
    });
    return first;
  }
  function updateContext() {
    const guide = templates.get(template.value);
    byId('ab-template-context').hidden = !guide;
    const list = byId('ab-template-verify');
    list.replaceChildren();
    if (guide) {
      byId('ab-template-title').textContent = 'Something you can prepare';
      byId('ab-template-deliverable').textContent = guide.deliverable;
      guide.verify.forEach(text => list.append(node('li', text)));
      // Only a build-validated public chapter ID ever becomes a link.
      byId('ab-template-link').setAttribute('href', '/nations/paths-to-action#pw-' + guide.id);
    }
  }
  function updatePreview() {
    validation();
    const record = read();
    const guide = templates.get(record.template);
    byId('ab-preview-template').textContent = guide ? 'Planning guide: ' + guide.title : 'No template selected';
    const content = byId('ab-preview-content');
    content.replaceChildren();
    function section(title, value) {
      const el = node('section','', 'ab-preview-section');
      el.append(node('h3', title), node('p', value));
      content.append(el);
    }
    ['issue','decision','body','authority'].forEach(key => section(labels[key], shown(record.fields[key])));
    const evidence = node('section','', 'ab-preview-section ab-preview-evidence');
    evidence.append(node('h3', 'Sources and their limits'));
    const list = document.createElement('ol');
    record.sources.forEach((row, index) => {
      const item = document.createElement('li');
      item.append(node('h4', 'Source ' + (index+1) + ': ' + shown(row.title)));
      item.append(node('p', 'Address: ' + (validURL(row.url) ? shown(row.url) : '[Needs correction; excluded from exports]'), 'ab-preview-address'));
      item.append(node('p', 'Date read: ' + (validReadDate(row.date) ? dateText(row.date) : '[Needs correction]')));
      item.append(node('p', 'Supports and limits: ' + shown(row.note)));
      list.append(item);
    });
    evidence.append(list); content.append(evidence);
    ['nextstep','unknowns','reviewer','permissions'].forEach(key => section(labels[key], shown(record.fields[key])));
    section(labels.verifydate, validDate(record.fields.verifydate) ? dateText(record.fields.verifydate) : '[Needs correction]');
  }
  function permitted() {
    const first = validation();
    if (first || !validRecord(read())) {
      status('Check the marked field before saving, downloading or printing. Your writing is still in the editor.');
      if (first) { first.focus(); first.reportValidity(); }
      return false;
    }
    return true;
  }
  function plainText(record) {
    const guide = templates.get(record.template);
    const lines = ['ZOTHEOS | ACTION BRIEF', 'Reader-prepared draft. Private preparation. Not submitted.', 'Evidence not automatically verified.', '', 'Planning guide: ' + (guide ? guide.title : 'None selected'), ''];
    ['issue','decision','body','authority'].forEach(key => { lines.push(labels[key].toUpperCase(), shown(record.fields[key]), ''); });
    lines.push('SOURCES AND THEIR LIMITS');
    record.sources.forEach((row,index) => lines.push('Source ' + (index+1) + ': ' + shown(row.title), 'Address: ' + shown(row.url), 'Date read: ' + dateText(row.date), 'Supports and limits: ' + shown(row.note), ''));
    ['nextstep','unknowns','reviewer','permissions','verifydate'].forEach(key => lines.push(labels[key].toUpperCase(), key === 'verifydate' ? dateText(record.fields[key]) : shown(record.fields[key]), ''));
    lines.push('Check current authority, eligibility, deadlines and permission. Exclude confidential or protected material from shared copies.', 'This brief is not legal advice, representation, community consent or a submitted application.', 'Preparation tool: https://zotheos.org/nations/action-brief', '');
    return lines.join('\n');
  }
  root.addEventListener('input', event => {
    if (event.target.matches('input, textarea')) updatePreview();
  });
  template.addEventListener('change', () => { updateContext(); updatePreview(); status('Planning guide changed. Your writing is unchanged and is not saved automatically.'); });
  byId('ab-save').addEventListener('click', () => {
    if (!permitted()) return;
    try {
      const serialized = JSON.stringify(read());
      if (serialized.length > MAX_STORED) throw new Error('length');
      localStorage.setItem(KEY, serialized);
      status('A copy was saved on this device. Later typing is not saved automatically.');
    } catch (_) { status('This browser could not save the copy. Your writing remains here. You can download TXT instead.'); }
  });
  byId('ab-load').addEventListener('click', () => {
    let saved;
    try { saved = localStorage.getItem(KEY); }
    catch (_) { status('This browser does not allow access to a saved copy. Your current writing is unchanged.'); return; }
    if (saved === null) { status('No saved copy was found on this device. Your current writing is unchanged.'); return; }
    let record;
    try {
      if (saved.length > MAX_STORED) throw new Error('length');
      record = JSON.parse(saved);
      if (!validRecord(record)) throw new Error('format');
    } catch (_) { status('The saved copy has an unsupported, damaged or oversized format. Your current writing is unchanged. Clear Saved Copy removes that copy.'); return; }
    template.value = record.template;
    Object.entries(fields).forEach(([key, el]) => { el.value = record.fields[key]; });
    sources.forEach((row, index) => Object.entries(row).forEach(([key, el]) => { el.value = record.sources[index][key]; }));
    updateContext(); updatePreview();
    status('Saved copy loaded into this tab. Changes from now on are not saved automatically.');
  });
  byId('ab-remove').addEventListener('click', () => {
    try { localStorage.removeItem(KEY); status('The saved copy was removed from this browser. Your current writing is unchanged. Downloaded and printed copies are separate.'); }
    catch (_) { status('This browser could not clear the saved copy. Your current writing is unchanged.'); }
  });
  byId('ab-download').addEventListener('click', () => {
    if (!permitted()) return;
    let address;
    try {
      address = URL.createObjectURL(new Blob([plainText(read())], {type:'text/plain;charset=utf-8'}));
      const link = document.createElement('a');
      link.href = address; link.download = 'zotheos-action-brief.txt'; link.hidden = true;
      document.body.append(link); link.click(); link.remove();
      setTimeout(() => URL.revokeObjectURL(address), 1000);
      status('TXT copy prepared. Check its contents and where your browser saved it before sharing.');
    } catch (_) { if (address) URL.revokeObjectURL(address); status('This browser could not create the TXT copy. Your writing remains here; Print Brief is another option.'); }
  });
  byId('ab-print').addEventListener('click', () => {
    if (!permitted()) return;
    updatePreview();
    status('Opening print options for the brief only. Choose your destination and check the preview before printing.');
    try { window.print(); } catch (_) { status('Print options could not open. Your writing remains here; Download TXT is another option.'); }
  });
  // Only a known public chapter identifier is read. No other parameter or hash fills private fields.
  try {
    const requested = new URLSearchParams(window.location.search).get('path');
    if (requested && templates.has(requested)) template.value = requested;
  } catch (_) { /* The unselected editor still works when location parsing is unavailable. */ }
  updateContext(); updatePreview();
  root.hidden = false;
}());
