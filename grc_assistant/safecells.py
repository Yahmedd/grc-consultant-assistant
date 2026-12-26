"""Spreadsheet output: text taken from client files must never run as a formula."""
import csv
import re

# Excel splits a CSV on the separator of the PC (";" in France), so a formula can also hide in the middle of a text.
INNER = re.compile(r"(?<=[;,\t\r\n])(?=[=+\-@])")


def safe(value):
    """A leading apostrophe makes Excel read the CSV cell as text; after a separator or a line break, a space does."""
    if not isinstance(value, str):
        return value
    if len(value) > 1 and value[0] in "=+-@\t\r":
        value = "'" + value
    return INNER.sub(" ", value)


class _Safe:
    def __init__(self, inner):
        self.inner = inner

    def writerow(self, row):
        return self.inner.writerow([safe(v) for v in row])

    def writerows(self, rows):
        for row in rows:
            self.writerow(row)


def writer(f, **kw):
    return _Safe(csv.writer(f, **kw))


def DictWriter(f, *args, **kw):
    w = csv.DictWriter(f, *args, **kw)
    w.writer = _Safe(w.writer)
    return w


def put(cell, value):
    """Write a value into an Excel cell, as text even when it starts with "="."""
    cell.value = value
    if cell.data_type == "f":
        cell.data_type = "s"


def as_text(wb):
    """For workbooks the assistant builds itself: it never writes formulas into cells."""
    for sheet in wb.worksheets:
        for row in sheet.iter_rows():
            for cell in row:
                if cell.data_type == "f":
                    cell.data_type = "s"
