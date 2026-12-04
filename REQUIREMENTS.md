# Requirements

These come from the rubric in `../course_documents/A9-rubric.md`. Marks are in brackets.

## Login

- The app asks for an Oracle username and password each time it starts, and never saves them.
- A failed login shows the reason and lets you try again.

## Menu (1 mark, plus 1.5 bonus for being graphical)

| Button | What it does |
|---|---|
| Drop Tables | Asks for confirmation, then deletes all 13 tables. Skips any that don't exist. |
| Create Tables | Creates all 13 tables, empty. |
| Populate Tables | Adds the sample data. If any row fails, adds nothing. |
| Query Tables | Opens the list of reports below. |
| Exit | Disconnects and closes the app. |

## Table screens (0.5 mark, plus 1.5 bonus for covering every table)

For each of the 13 tables, you can:

- see all its records
- search by picking a column and typing the text to find
- add a record
- edit a record
- delete a record

The database creates new IDs. The exceptions are Book, Movie, Fictional and Non_Fictional, where you type the ID of an existing Media record. You also type IDs to link records, such as the member and item for a loan.

Branch has no details to edit, because its ID is its only column.

## Reports

Picking a report runs its query and shows the results in a table.

| Report | Query from |
|---|---|
| Members with items on loan | A5 |
| Members with no fines | A5 |
| Items never loaned | A5 |
| Fine summary | A5 |
| Times each title was loaned | A5 |
| Branches with above-average fines | A5 |
| Pending reservations in queue order | A4 |
| Fines with member and title | A4 |
| Members who have borrowed a movie | A4 |
| Members waiting on a reservation | A4 |

## Errors

When the database refuses a change, the app explains why in plain words and keeps running. For example, deleting a member who has loans is refused, because those loans need the member.

## Database and code quality (0.5 mark, shared with the table screens' 0.5)

- The tables are in 3NF and BCNF, and contain sample data.
- The code is formatted consistently. Functions and reports have comments saying what they do.

## Not included

- Special screens for checking out or returning items. To return an item, edit its loan's end date.
- A box for typing your own SQL.
- Dropdown lists for choosing linked records.
