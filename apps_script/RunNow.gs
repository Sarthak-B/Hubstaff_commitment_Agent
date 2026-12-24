/**
 * "Commitment Agent" menu for the Control Panel spreadsheet.
 * Paste into Extensions > Apps Script of the Control Panel.
 * In Project Settings > Script properties add:
 *   GITHUB_REPO  = owner/repo
 *   GITHUB_TOKEN = a fine-grained token with "Contents: read & write" on that repo only
 */
function onOpen() {
  SpreadsheetApp.getUi()
    .createMenu('Commitment Agent')
    .addItem('Run for yesterday (everyone)', 'runAll')
    .addItem('Run for a department…', 'runDepartment')
    .addItem('Run for an employee…', 'runEmployee')
    .addToUi();
}

function runAll() { dispatch_({}); }

function runDepartment() {
  var v = ask_('Department name (as in Employees tab):');
  if (v) dispatch_({ department: v });
}

function runEmployee() {
  var v = ask_('Employee name (as in Employees tab):');
  if (v) dispatch_({ employee: v });
}

function ask_(msg) {
  var ui = SpreadsheetApp.getUi();
  var date = ui.prompt('Date (YYYY-MM-DD), leave empty for yesterday').getResponseText().trim();
  var r = ui.prompt(msg);
  if (r.getSelectedButton() !== ui.Button.OK) return null;
  ask_.date = date;
  return r.getResponseText().trim();
}

function dispatch_(payload) {
  if (ask_.date) payload.date = ask_.date;
  var props = PropertiesService.getScriptProperties();
  var res = UrlFetchApp.fetch('https://api.github.com/repos/' + props.getProperty('GITHUB_REPO') + '/dispatches', {
    method: 'post',
    contentType: 'application/json',
    headers: { Authorization: 'Bearer ' + props.getProperty('GITHUB_TOKEN'), Accept: 'application/vnd.github+json' },
    payload: JSON.stringify({ event_type: 'run-commitment', client_payload: payload }),
    muteHttpExceptions: true,
  });
  SpreadsheetApp.getUi().alert(res.getResponseCode() === 204
    ? 'Started. Results appear in the Run Log tab in a few minutes.'
    : 'Could not start: ' + res.getContentText());
}
