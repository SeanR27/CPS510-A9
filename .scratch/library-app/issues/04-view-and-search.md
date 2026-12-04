# 04: View and search any table

**What to build:** The main window lists all 13 tables on the left. Clicking one shows its records, and you can search one column for some text. All tables share one screen. Covers spec stories 32–36.

**Blocked by:** 02 (Drop, create and populate the tables)

**Status:** ready-for-agent

- [ ] The screen gets its columns from the query results, with no separate code for each table.
- [ ] Tests show that search passes the typed text as a separate value, never as part of the SQL.

Checked by the student, using the school server:

- [ ] All 13 tables open and show their records.
- [ ] Searching members by `Last_Name` for "pat" finds Patel.
- [ ] Searching works on a number column and a date column, such as loans that started in 2026-08.
- [ ] An empty search shows every record.
