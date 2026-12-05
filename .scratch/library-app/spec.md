# Library database app

Status: ready-for-agent

## Problem Statement

The library's database works, but the only way to use it is to write SQL. Library employees can't look up a Member, record a loan or correct an address without knowing the tables and the query language.

The student who built it also has to demo it for CPS510 Assignment 9. That needs a working menu, a screen for every table, and code they can explain aloud.

## Solution

A desktop app that connects to the library database on the school's Oracle server. After logging in, you see one window:

- Buttons across the top drop, create and populate the tables, open the reports, and exit.
- A list on the left shows all 13 tables.
- Clicking a table shows its records, with search, add, edit and delete.

## User Stories

### Tables and sample data (stage 1)

1. As a student, I want every table to be in 3NF and BCNF, so that the database meets the rubric.
2. As a student, I want sample data in every table, so that each screen and report has something to show.
3. As a library employee, I want addresses split into street, city and postal code, so that I can search by city.
4. As a library employee, I want the database to reject a repeated ISBN, so that a book isn't entered twice.
5. As a library employee, I want the database to create IDs for new records, so that I don't have to find an unused number.

### Login and menu (stage 2)

6. As a library employee, I want to log in with my Oracle username and password, so that only people with an account can use the database.
7. As a library employee, I want my password hidden as I type it, so that nobody can read it over my shoulder.
8. As a library employee, I want my login never saved, so that it can't leak through a file or Git.
9. As a library employee, I want to know why a login failed and try again, so that a typo doesn't force me to restart the app.
10. As a student off campus, I want a connection failure to mention the TMU VPN, so that I know what to check first.
11. As a student, I want to drop all the tables with one button, so that I can start the demo from nothing.
12. As a student, I want to confirm before the tables are dropped, so that a stray click doesn't delete my data.
13. As a student, I want Drop Tables to skip missing tables, so that it works even if some were already deleted.
14. As a student, I want to create all the tables with one button, so that I don't need SQL Developer.
15. As a student, I want Create Tables to tell me to drop the tables first if they already exist, so that I know how to fix it.
16. As a student, I want to add all the sample data with one button, so that the app is ready to demo.
17. As a student, I want Populate Tables to add everything or nothing, so that I never end up with half the sample data.
18. As a student, I want a message when a menu action finishes, so that I know it worked.
19. As a library employee, I want Exit to disconnect and close the app, so that no connection is left open.

### Reports (stage 3)

20. As a library employee, I want to pick a report from a list, so that I can get answers without writing SQL.
21. As a library employee, I want report results in a table with column names, so that I can read them easily.
22. As a library employee, I want to see which members have items on loan, so that I know who has what.
23. As a library employee, I want to see which members have no fines, so that I know whose record is clear.
24. As a library employee, I want to see which Items have never been loaned, so that I can decide what to keep.
25. As a library employee, I want the number of fines and the lowest, highest and average amounts, so that I understand fines overall.
26. As a library employee, I want to see how often each Media title was loaned, so that I know what's popular.
27. As a library employee, I want to see which branches have above-average fines, so that I know where late returns are a problem.
28. As a library employee, I want pending reservations in queue order, so that I know who is next for each title.
29. As a library employee, I want each fine listed with its member and title, so that I can answer questions about it.
30. As a library employee, I want to see which members have borrowed a movie, so that I know who uses the movie collection.
31. As a library employee, I want to see which titles members are waiting for, so that I can tell them when one is available.

### View and search (stage 4)

32. As a library employee, I want to click any of the 13 tables and see its records, so that I can find information in one place.
33. As a library employee, I want to search one column for some text, so that I can find a specific record.
34. As a library employee, I want search to ignore capital letters and match part of a value, so that "pat" finds "Patel".
35. As a library employee, I want to search number and date columns too, so that I can find loans from a certain month.
36. As a library employee, I want an empty search to show every record, so that I can get back to the full list.

### Add, edit and delete (stage 5)

37. As a library employee, I want to add a record to any table, so that the database stays current.
38. As a library employee, I want to type the Media ID when adding a Book, Movie, Fictional or Non_Fictional record, so that it belongs to the right title.
39. As a library employee, I want to link records by typing their IDs, so that a loan names the right Member and Item.
40. As a library employee, I want the edit form to start with the current values, so that I only retype what changed.
41. As a library employee, I want a record's ID to stay fixed when I edit it, so that records linked to it stay linked.
42. As a library employee, I want to return an Item by editing its loan's end date, so that the loan shows as finished.
43. As a library employee, I want to delete a record, so that I can remove mistakes.
44. As a library employee, I want the app to refuse to delete a record that others link to, so that I don't lose those records.
45. As a library employee, I want to leave optional fields blank, so that I can save a record before I have every detail.
46. As a library employee, I want the list to refresh after a change, so that I can see it was saved.
47. As a library employee, I want a plain explanation when a change is refused, so that I know what to fix.
48. As a library employee, I want the app to keep running after an error, so that I can correct the problem and continue.

## Implementation Decisions

**Modules**

- The database module holds every SQL operation and is the only one that uses the Oracle driver. It can connect, drop, create and populate the tables, fetch and search records, add, edit and delete a record, and run a report.
- Its functions take the open connection as an argument, so tests can pass in a fake one.
- It turns Oracle errors into its own error type with a plain message. The windows only show that message.
- One table screen serves all 13 tables. It gets its columns from the query results.
- The reports module holds each report's name and SQL, with a comment saying what question it answers.

**Error messages**

The app explains these cases in its own words, and shows Oracle's message for anything else:

- The record is linked to by others, so it can't be deleted.
- A linked ID doesn't exist.
- A value that must be unique is already used.
- A required field is blank.
- A value breaks a rule, such as a negative fine.
- The tables already exist, or haven't been created yet.

**Saving changes**

- Each add, edit or delete is committed right away. Any error triggers a rollback.
- Populate Tables commits once, after the last row.
- Oracle saves each dropped or created table immediately. If Create Tables fails partway, run Drop Tables and then Create Tables again.

**Tables**

- The columns, links and changes from Assignment 3 are in docs/DATA_MODEL.md.
- Every table's first column is its ID. Edit and delete rely on this.
- Branch has only an ID, so you can add and delete branches but not edit them.

The SQL rules and connection details are in docs/ARCHITECTURE.md, and the reasons behind these choices are in docs/DECISIONS.md.

## Testing Decisions

- There is one place to test: the database module's functions, called with a fake connection. The fake records the SQL and values it receives and any commits or rollbacks. It can also return rows or raise an Oracle error.
- A good test checks what a caller or the database would notice, such as whether a failed change was rolled back. It doesn't check private helpers or the exact spacing of the SQL.
- The tests cover these behaviours:
  - Drop Tables tries all 13 tables and skips missing ones.
  - Create Tables sends 13 `CREATE TABLE` statements from the real script.
  - Populate Tables sends only `INSERT` statements from the real script, and commits once. This catches a stray semicolon or SQL*Plus command.
  - If a row fails, Populate Tables rolls back and commits nothing.
  - Search passes the typed text as a separate value, never as part of the SQL.
  - Adding a record lets Oracle create the ID, except in the four tables that reuse a Media ID. Adding a branch works with no other values.
  - Each case under "Error messages" gives its plain explanation.
- There are no earlier tests to copy. Use Python's built-in `unittest`.
- The student checks the windows and the real Oracle server by hand, using each stage's "Done when" in docs/ROADMAP.md. Fake-connection tests can't catch SQL that only Oracle would reject.

## Out of Scope

- Special screens for checking out or returning Items.
- A box for typing SQL.
- Dropdown lists for choosing linked records.
- Calculating fines or moving reservation queues automatically.
- Connecting to a local Oracle database.
- Recording which employee created a loan.
- Reconnecting automatically. If the connection drops, restart the app.

## Further Notes

- Build the stages in docs/ROADMAP.md order. Stage 6 is demo practice, so it has no code.
- Stage 1 and the automated tests don't need the database. From stage 2, the student needs the TMU VPN when off campus.
- Drop Tables deletes real tables in the student's school account, probably including the ones from Assignments 3 to 5. Only the student should run it.
- The school server's Oracle version hasn't been checked. Automatic IDs need Oracle 12c or newer, and the course notes say the school runs 23ai.
