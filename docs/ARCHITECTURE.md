# Architecture

The Tkinter window calls functions in `database.py`, which send SQL to the school's Oracle server through the `oracledb` driver.

| File | Job |
|---|---|
| `main.py` | Login form, then the main window: menu buttons on top, table list on the left. Query Tables opens the reports window. |
| `table_screen.py` | The one screen all 13 tables share: records, search, add, edit, delete. Reports use its results table too. |
| `reports.py` | Each report's name and SQL |
| `database.py` | Connects and runs all SQL. No other app file uses `oracledb`. |
| `sql/create_tables.sql` | Creates the tables |
| `sql/populate_tables.sql` | Adds the sample data |
| `test_database.py` | Tests that run without a database |

## Connection

- Server: `orsrv1.cs.torontomu.ca:1521/orcldb`. It needs the TMU VPN when you're off campus.
- The app keeps one connection open from login until exit.
- Right after connecting, the app sets Oracle's date and timestamp formats to `YYYY-MM-DD HH24:MI:SS`. Python shows dates the same way, so a date can go from the screen to the database and back as plain text.

## How one screen serves every table

1. `database.py` has a `TABLES` list with the 13 table names. The table list on the left and Drop Tables both use it.
2. When you click a table, the app runs `SELECT * FROM` that table. The driver returns the column names with the rows, so the screen knows which columns and form fields to show.
3. The first column of every table is its ID, so edit and delete find a record by that column.
4. When adding a record, the app sends `DEFAULT` as the ID so Oracle creates it. Book, Movie, Fictional and Non_Fictional send the ID you typed.

## Rules for SQL

- Values you type are always passed as bind variables (such as `:1`), never joined into the SQL text.
- Table and column names can't be bind variables. They come only from `TABLES` and the driver's column names, never from typed text.
- Each add, edit or delete is saved with a commit right away. Any error triggers a rollback.
- The app splits each `.sql` file into statements at every semicolon. Semicolons can't appear inside comments or data.
- The `.sql` files hold only SQL. SQL*Plus commands such as `SET DEFINE OFF` fail in the driver.
- Drop Tables uses `DROP TABLE ... CASCADE CONSTRAINTS` and ignores the "table does not exist" error (ORA-00942).

## Known limit

The window freezes while a query runs. That's fine for tables this small.
