/**
 * Spunky Spirits Brand License: intro call booking back end.
 * Runs as joel@spunkyspiritshq.com (Apps Script web app: Execute as Me, Access: Anyone).
 *
 * GET  ?action=slots           -> open 30-minute slots inside "Intro call hours" blocks
 * POST {answers, contact, slot} -> re-checks fit and the slot, creates the calendar event,
 *                                  emails Joel, logs a row in the "Intro call leads" sheet
 *
 * Availability lives on Joel's calendar: any event titled exactly "Intro call hours" is
 * bookable time. Everything else on the calendar (except all-day events) blocks time.
 */

var CONFIG = {
  BLOCK_TITLE: 'Intro call hours',
  TIMEZONE: 'America/New_York',
  CALL_MINUTES: 30,
  BUFFER_MINUTES: 30,          // kept free before and after every other event and booked call
  MIN_NOTICE_HOURS: 12,
  MAX_DAYS_AHEAD: 60,
  NOTIFY_EMAIL: 'joel@spunkyspiritshq.com',
  SHEET_NAME: 'Intro call leads',
  CAPITAL_FLOOR_FAILS: ['under30'],
  VENUE_FAILS: ['rather_not']
};

var LABELS = {
  capital: { under30: 'Under $30K', '30-45': '$30K–$45K', '45-60': '$45K–$60K', '60plus': '$60K+' },
  role: { sales: 'Sales or account rep', manager: 'Restaurant, bar or venue manager', events: 'Event, wedding or catering professional', owner: 'Business owner', bartender: 'Bartender or bar manager', other: 'Other' },
  exp: { none: 'None yet', worked: 'Has bartended or worked events', managed: 'Has managed a bar or run events', owns: 'Owns an event or hospitality business' },
  venues: { now: "It's what I do now", comfortable: 'Comfortable', learn: "I'd learn", rather_not: "I'd rather not" }
};

/* ---------- Web app entry points ---------- */

function doGet(e) {
  var action = (e && e.parameter && e.parameter.action) || '';
  if (action === 'slots') return json_({ ok: true, timezone: CONFIG.TIMEZONE, slots: getOpenSlots_() });
  return json_({ ok: true, service: 'spunky-intro-call' });
}

function doPost(e) {
  var data;
  try { data = JSON.parse(e.postData.contents); } catch (err) { return json_({ ok: false, error: 'bad_request' }); }

  if (data.website) return json_({ ok: true, booked: true }); // honeypot filled: quietly ignore bots

  var a = data.answers || {}, c = data.contact || {};
  var problem = validate_(a, c, data.slot);
  if (problem) return json_({ ok: false, error: problem });

  if (/^(tampa, fl|buffalo, ny)$/i.test(String(a.area).trim())) return json_({ ok: false, error: 'area_taken' });
  if (CONFIG.CAPITAL_FLOOR_FAILS.indexOf(a.capital) > -1 || CONFIG.VENUE_FAILS.indexOf(a.venues) > -1) {
    return json_({ ok: false, error: 'not_a_fit' });
  }

  var lock = LockService.getScriptLock();
  if (!lock.tryLock(20000)) return json_({ ok: false, error: 'busy_try_again' });
  try {
    var start = new Date(data.slot);
    var stillOpen = getOpenSlots_().some(function (s) { return s === start.toISOString(); });
    if (!stillOpen) return json_({ ok: false, error: 'slot_taken' });

    var end = new Date(start.getTime() + CONFIG.CALL_MINUTES * 60000);
    var event = createBooking_(start, end, a, c);
    var flags = flags_(a), warnings = [];
    try { logRow_(start, a, c, flags, event.getId()); } catch (err) { warnings.push('sheet: ' + err); console.error(err); }
    try { notify_(start, a, c, flags); } catch (err) { warnings.push('email: ' + err); console.error(err); }
    return json_({ ok: true, booked: true, start: start.toISOString(), warnings: warnings });
  } catch (err) {
    console.error(err);
    return json_({ ok: false, error: 'server_error', detail: String(err) });
  } finally {
    lock.releaseLock();
  }
}

/* ---------- Availability ---------- */

function getOpenSlots_() {
  var cal = CalendarApp.getDefaultCalendar();
  var now = new Date();
  var earliest = new Date(now.getTime() + CONFIG.MIN_NOTICE_HOURS * 3600000);
  var horizon = new Date(now.getTime() + CONFIG.MAX_DAYS_AHEAD * 86400000);
  var events = cal.getEvents(now, horizon);

  var blocks = [], busy = [];
  events.forEach(function (ev) {
    if (ev.isAllDayEvent()) return;
    var status = ev.getMyStatus && ev.getMyStatus();
    if (status === CalendarApp.GuestStatus.NO) return;
    var item = { s: ev.getStartTime().getTime(), e: ev.getEndTime().getTime() };
    if (ev.getTitle().trim().toLowerCase() === CONFIG.BLOCK_TITLE.toLowerCase()) blocks.push(item);
    else busy.push(item);
  });

  var step = CONFIG.CALL_MINUTES * 60000, buf = CONFIG.BUFFER_MINUTES * 60000;
  var seen = {}, slots = [];
  blocks.forEach(function (b) {
    for (var t = b.s; t + step <= b.e; t += step) {
      if (t < earliest.getTime()) continue;
      var s = t, e = t + step;
      var clash = busy.some(function (x) { return x.s < e + buf && x.e > s - buf; });
      if (!clash && !seen[s]) { seen[s] = true; slots.push(s); }
    }
  });
  slots.sort(function (x, y) { return x - y; });
  return slots.map(function (t) { return new Date(t).toISOString(); });
}

/* ---------- Booking ---------- */

function createBooking_(start, end, a, c) {
  var name = (c.first + ' ' + c.last).trim();
  var area = areaLabel_(a.area);
  var description = [
    'Spunky Spirits Brand License: 30-minute intro call by phone.',
    'Joel will call you at ' + c.phone + '.',
    '',
    'Need to reschedule? Reply to this invite or email ' + CONFIG.NOTIFY_EMAIL + ' at least 24 hours ahead.',
    '',
    'Your answers:',
    'Area: ' + area,
    'Can invest within 90 days: ' + LABELS.capital[a.capital],
    'Describes you: ' + roleLabel_(a),
    'Bar and event experience: ' + LABELS.exp[a.exp],
    'Winning venues as referral partners: ' + LABELS.venues[a.venues]
  ].join('\n');

  var event = CalendarApp.getDefaultCalendar().createEvent(
    'Intro call (phone): ' + name + ' · ' + area,
    start, end,
    { description: description, location: 'Phone: ' + c.phone, guests: c.email, sendInvites: true }
  );
  try { event.setGuestsCanSeeOtherGuests(false); event.addPopupReminder(15); } catch (err) { console.error(err); }
  return event;
}

function notify_(start, a, c, flags) {
  var when = Utilities.formatDate(start, CONFIG.TIMEZONE, "EEEE, MMMM d 'at' h:mm a z");
  var name = (c.first + ' ' + c.last).trim();
  var body = [
    'New intro call booked: ' + when,
    '',
    'Name: ' + name,
    'Phone: ' + c.phone,
    'Email: ' + c.email,
    'Area: ' + areaLabel_(a.area),
    '',
    'Can invest within 90 days: ' + LABELS.capital[a.capital],
    'Describes them: ' + roleLabel_(a),
    'Bar and event experience: ' + LABELS.exp[a.exp],
    'Winning venues as referral partners: ' + LABELS.venues[a.venues],
    '',
    'Worth probing on the call: ' + (flags.length ? flags.join('; ') : 'nothing flagged'),
    '',
    'Source: ' + (a.source || 'direct')
  ].join('\n');
  MailApp.sendEmail({ to: CONFIG.NOTIFY_EMAIL, subject: 'Intro call booked: ' + name + ' (' + areaLabel_(a.area) + '), ' + when, body: body, replyTo: c.email });
}

function logRow_(start, a, c, flags, eventId) {
  var sheet = getSheet_();
  sheet.appendRow([
    new Date(), Utilities.formatDate(start, CONFIG.TIMEZONE, 'yyyy-MM-dd HH:mm'), (c.first + ' ' + c.last).trim(),
    c.email, c.phone, areaLabel_(a.area), LABELS.capital[a.capital], roleLabel_(a), LABELS.exp[a.exp],
    LABELS.venues[a.venues], flags.join('; '), a.source || 'direct', 'Booked', eventId
  ]);
}

function getSheet_() {
  var props = PropertiesService.getScriptProperties();
  var id = props.getProperty('SHEET_ID');
  var ss;
  if (id) { try { ss = SpreadsheetApp.openById(id); } catch (err) { ss = null; } }
  if (!ss) {
    ss = SpreadsheetApp.create(CONFIG.SHEET_NAME);
    props.setProperty('SHEET_ID', ss.getId());
    ss.getSheets()[0].appendRow(['Submitted', 'Call time (ET)', 'Name', 'Email', 'Phone', 'Area', 'Can invest', 'Describes them', 'Bar/event experience', 'Venues', 'Flags', 'Source', 'Status', 'Calendar event ID']);
    ss.getSheets()[0].setFrozenRows(1);
  }
  return ss.getSheets()[0];
}

/* ---------- Helpers ---------- */

function validate_(a, c, slot) {
  if (!LABELS.capital[a.capital] || !LABELS.role[a.role] || !LABELS.exp[a.exp] || !LABELS.venues[a.venues] || !a.area) return 'missing_answers';
  if (!c.first || !c.last) return 'missing_name';
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(c.email || '')) return 'bad_email';
  var digits = String(c.phone || '').replace(/\D/g, '');
  if (digits.length === 11 && digits[0] === '1') digits = digits.slice(1);
  if (digits.length !== 10) return 'bad_phone';
  c.phone = '(' + digits.slice(0, 3) + ') ' + digits.slice(3, 6) + '-' + digits.slice(6);
  if (!a.understood || !c.attend) return 'missing_confirmation';
  if (!slot || isNaN(new Date(slot).getTime())) return 'missing_slot';
  ['first', 'last', 'email'].forEach(function (k) { c[k] = String(c[k]).slice(0, 120).trim(); });
  a.area = String(a.area).slice(0, 120);
  if (a.roleOther) a.roleOther = String(a.roleOther).slice(0, 120);
  if (a.source) a.source = String(a.source).slice(0, 200);
  return '';
}

function flags_(a) {
  var f = [];
  if (a.exp === 'none') f.push('no bar or event experience');
  if (a.role === 'bartender' && (a.venues === 'learn')) f.push('bartender, would need to learn venue sales');
  else if (a.venues === 'learn') f.push('would need to learn venue sales');
  if (!/, FL$/.test(String(a.area))) f.push('area outside Florida');
  return f;
}

function areaLabel_(area) {
  area = String(area || '');
  if (area.indexOf(',') > -1) return area;
  if (area.indexOf('other:') === 0) return 'Other: ' + area.slice(6).trim();
  return area.split('-').map(function (w) { return w.charAt(0).toUpperCase() + w.slice(1); }).join(' ');
}

function roleLabel_(a) {
  return a.role === 'other' && a.roleOther ? 'Other: ' + a.roleOther : LABELS.role[a.role];
}

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

/* Run once from the editor to grant permissions and create the leads sheet. */
function setup() {
  Logger.log('Sheet: ' + getSheet_().getParent().getUrl());
  Logger.log('Open slots found: ' + getOpenSlots_().length);
}

/* Run from the editor to test the sheet and email steps without booking. */
function testNotifyAndLog() {
  var a = { capital: '45-60', role: 'sales', exp: 'worked', venues: 'comfortable', area: 'orlando', source: 'editor test' };
  var c = { first: 'TEST', last: 'Editor', email: CONFIG.NOTIFY_EMAIL, phone: '(813) 555-0100' };
  var start = new Date(Date.now() + 86400000);
  logRow_(start, a, c, flags_(a), 'test');
  notify_(start, a, c, flags_(a));
  Logger.log('sheet and email OK');
}
