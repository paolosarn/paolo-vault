// AUTO-SORT ON EDIT — Google Sheets only
// Extensions → Apps Script → paste this → Save. That's it.
// Whenever Client (col A) or Status (col C) changes, the table re-sorts:
// ACTIVE first, PAUSE second, alphabetical within each. Blank rows stay at the bottom.

function onEdit(e) {
  var sheet = e.range.getSheet();
  if (sheet.getName() !== "Client Assignments") return;

  var col = e.range.getColumn();
  if (col !== 1 && col !== 3) return;

  var HEADER_ROW = 4;
  var SORTKEY_COL = 19;   // hidden column S — already handles ACTIVE/PAUSE/blank ordering
  var first = HEADER_ROW + 1;
  var lastCol = sheet.getLastColumn();
  var lastRow = sheet.getLastRow();   // only rows with content (the formula buffer counts)

  sheet.getRange(first, 1, lastRow - first + 1, lastCol)
       .sort([{ column: SORTKEY_COL, ascending: true }]);
}
