/**
 * virtual Grand Rounds programme: daily copy from Professor Lim's sheet to the website.
 *
 * Runs in Professor Lim's Google account (Apps Script), every day between 5pm and 6pm UK time.
 * On 1 January it moves to the new year's tab, and the website's year follows.
 * It reads the main tab of the vGR programme sheet and the Photos tab, keeps only what the
 * website shows (date, title, first speaker, institution, photo link; never email addresses),
 * and only names a speaker once the Status column (J) says "Confirmed": until then the talk is
 * listed with its title and "Speaker to be confirmed", with no name, institution or photo,
 * and saves it to _data/vgr-programme.csv in GitHub if anything changed. GitHub then rebuilds
 * the vGR page from that file (.github/workflows/vgr-sync.yml runs tools/vgr-sync/sync.py).
 *
 * Setup and testing: tools/vgr-sync/README.md. Master copy: this file in GitHub.
 */
var SHEET_ID = '1E8TL6qWcpl7RqUT46GPLmxMvM08R-h863AVdJJajmJM';
// The programme tab: the tab named with this year (e.g. "2027"), so the website moves to next
// year's programme on 1 January even if its tab was started earlier. Before then (December 2026,
// when the site launches with 2027) it uses the next year's tab; if no tab is named with a year
// of this year or later, the latest one, or else the first tab.
var PHOTOS_TAB = 'Photos';
var REPO = 'drericlim/drericlim.github.io';
var PATH = '_data/vgr-programme.csv';
var NOTIFY = Session.getEffectiveUser().getEmail();

/** Run once: checks the token and sets the daily trigger (replacing any earlier one). */
function setUp() {
  ScriptApp.getProjectTriggers().forEach(function (t) {
    if (t.getHandlerFunction() === 'syncVgrProgramme') ScriptApp.deleteTrigger(t);
  });
  ScriptApp.newTrigger('syncVgrProgramme').timeBased().everyDays(1).atHour(17).inTimezone('Europe/London').create();
  token_();
  Logger.log('Daily trigger set for 5pm to 6pm UK time. Running once now:');
  syncVgrProgramme();
}

/** The daily job. Can also be run by hand to update the website straight away. */
function syncVgrProgramme() {
  try {
    var csv = buildCsv_();
    var current = getFile_();
    if (current && current.text === csv) { Logger.log('No change to the programme.'); return; }
    putFile_(csv, current && current.sha);
    Logger.log('Programme saved to GitHub; the website updates within a few minutes.');
  } catch (e) {
    MailApp.sendEmail(NOTIFY, 'vGR programme sync failed', 'The daily copy of the vGR programme to drericlim.com failed:\n\n' + e + '\n\nSee tools/vgr-sync/README.md.');
    throw e;
  }
}

function buildCsv_() {
  var ss = SpreadsheetApp.openById(SHEET_ID);
  var years = ss.getSheets().filter(function (s) { return /^\d{4}$/.test(s.getName().trim()); });
  years.sort(function (a, b) { return Number(a.getName()) - Number(b.getName()); });
  var thisYear = Number(Utilities.formatDate(new Date(), 'Europe/London', 'yyyy'));
  var main = years.filter(function (s) { return Number(s.getName()) >= thisYear; })[0]
    || years[years.length - 1] || ss.getSheets()[0];
  var values = main.getDataRange().getValues();
  var shown = main.getDataRange().getDisplayValues();
  var head = values[0].map(function (h) { return String(h).trim().toLowerCase(); });
  var col = function (name) {
    var i = head.indexOf(name);
    if (i < 0) throw new Error('Column "' + name + '" not found in the ' + main.getName() + ' tab.');
    return i;
  };
  var cDate = col('date'), cTitle = col('topic'), cSpeaker = col('speaker 1'), cInst = col('institution 1');
  var cStatus = col('status');

  var photos = {};
  var p = ss.getSheetByName(PHOTOS_TAB);
  if (p) p.getDataRange().getDisplayValues().slice(1).forEach(function (r) {
    if (r[0] && r[1]) photos[clean_(r[0]).toLowerCase()] = r[1].trim();
  });

  var out = [['Date', 'Title', 'Speaker', 'Institution', 'Photo']];
  for (var i = 1; i < values.length; i++) {
    var d = values[i][cDate];
    if (d === '' || d === null) continue;
    var date = d instanceof Date ? Utilities.formatDate(d, 'Europe/London', 'dd/MM/yyyy') : String(shown[i][cDate]).trim();
    var speaker = clean_(shown[i][cSpeaker]);
    var title = String(shown[i][cTitle]).trim();
    // Invited but not yet accepted: show the title only. The name never leaves the sheet.
    if (speaker && !/^confirmed/i.test(String(shown[i][cStatus]).trim())) {
      out.push([date, title, 'TBC', '', '']);
      continue;
    }
    out.push([date, title, speaker, String(shown[i][cInst]).trim(), photos[speaker.toLowerCase()] || '']);
  }
  return out.map(function (r) { return r.map(csvCell_).join(','); }).join('\n') + '\n';
}

/** Removes private notes in brackets after a name, e.g. "Charles Swanton (500)". */
function clean_(s) { return String(s).replace(/\s*\(.*?\)/g, '').trim(); }
function csvCell_(s) { s = String(s); return /[",\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s; }

function token_() {
  var t = PropertiesService.getScriptProperties().getProperty('GITHUB_TOKEN');
  if (!t) throw new Error('Add the GitHub token as the script property GITHUB_TOKEN (README step 6).');
  return t;
}

function api_(method, body) {
  var opts = { method: method, muteHttpExceptions: true, contentType: 'application/json',
    headers: { Authorization: 'Bearer ' + token_(), Accept: 'application/vnd.github+json' } };
  if (body) opts.payload = JSON.stringify(body);
  return UrlFetchApp.fetch('https://api.github.com/repos/' + REPO + '/contents/' + PATH, opts);
}

function getFile_() {
  var r = api_('get');
  if (r.getResponseCode() === 404) return null;
  if (r.getResponseCode() !== 200) throw new Error('GitHub said ' + r.getResponseCode() + ': ' + r.getContentText());
  var j = JSON.parse(r.getContentText());
  return { sha: j.sha, text: Utilities.newBlob(Utilities.base64Decode(j.content.replace(/\n/g, ''))).getDataAsString('UTF-8') };
}

function putFile_(text, sha) {
  var body = { message: 'virtual Grand Rounds: programme updated from the sheet',
    content: Utilities.base64Encode(text, Utilities.Charset.UTF_8), branch: 'main' };
  if (sha) body.sha = sha;
  var r = api_('put', body);
  if (r.getResponseCode() !== 200 && r.getResponseCode() !== 201) throw new Error('GitHub said ' + r.getResponseCode() + ': ' + r.getContentText());
}
