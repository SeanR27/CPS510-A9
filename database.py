"""Connects to the library database and runs all its SQL. No other app file uses the Oracle driver."""

from contextlib import suppress
from pathlib import Path

import oracledb

SERVER = "orsrv1.cs.torontomu.ca:1521/orcldb"
UNREACHABLE = "Can't reach the school server. If you're off campus, check that the TMU VPN is on."

# Show a fine of 4 as "4" instead of "4.0", so searching for what's on the screen finds it
oracledb.defaults.fetch_decimals = True

TABLES = [
    "Branch", "Building", "Media", "Book", "Movie", "Fictional", "Non_Fictional",
    "Item", "Member", "Employee", "Loan", "Reservation", "Fine",
]

# These tables reuse a Media record's ID, so you type it. Oracle creates the ID in the others.
TYPED_ID_TABLES = ["Book", "Movie", "Fictional", "Non_Fictional"]

# What the app says for each Oracle error it explains in its own words
PLAIN_MESSAGES = {
    "ORA-01017": "Wrong username or password.",
    "ORA-00001": "Nothing was saved, because that ID or unique value is already in the database.",
    "ORA-00942": "The tables haven't been created yet. Use Create Tables first.",
    "ORA-00955": "The tables already exist. Use Drop Tables first.",
    "ORA-02292": "This record can't be deleted, because other records link to it.",
    "ORA-02291": "Nothing was saved, because a linked ID doesn't exist.",
    # Oracle has one error for adding a record with a required field blank, and another for clearing one later
    "ORA-01400": "Nothing was saved, because a required field is blank.",
    "ORA-01407": "Nothing was saved, because a required field is blank.",
    # These are the only two CHECK rules in create_tables.sql
    "ORA-02290": "Nothing was saved. A fine can't be negative, and a reservation's status must be "
                 "Pending, Fulfilled or Cancelled.",
}


class LibraryError(Exception):
    """A database problem, with a plain message the windows can show."""


def connect(username, password):
    """Logs in to the school server and returns the open connection."""
    if not username or not password:
        raise LibraryError("Enter your username and password.")

    try:
        # The driver waits 20 seconds by default, long enough for the frozen window to look crashed
        connection = oracledb.connect(user=username, password=password, dsn=SERVER, tcp_connect_timeout=5)

        # Show dates the way Python does, so they can go to the screen and back as plain text
        connection.cursor().execute(
            "ALTER SESSION SET NLS_DATE_FORMAT = 'YYYY-MM-DD HH24:MI:SS' "
            "NLS_TIMESTAMP_FORMAT = 'YYYY-MM-DD HH24:MI:SS'"
        )
        return connection
    except OSError:
        # The server's address couldn't be found, which the driver doesn't report as its own error
        raise LibraryError(UNREACHABLE)
    except oracledb.Error as error:
        code = error.args[0].full_code
        # DPY-6005: couldn't connect. DPY-4011: the network cut the connection off.
        # Oracle's message is included because the cause can also be the server, such as a version too old.
        if code in ("DPY-6005", "DPY-4011"):
            raise LibraryError(f"{UNREACHABLE}\n\n{error}")
        raise LibraryError(plain_message(error))


def drop_tables(connection):
    """Deletes all 13 tables, skipping any that don't exist."""
    for table in TABLES:
        try:
            connection.cursor().execute(f"DROP TABLE {table} CASCADE CONSTRAINTS")
        except oracledb.Error as error:
            # ORA-00942: the table doesn't exist, so there's nothing to drop
            if error.args[0].full_code != "ORA-00942":
                raise LibraryError(plain_message(error))


def create_tables(connection):
    """Creates all 13 tables, empty. Oracle saves each one immediately."""
    run_script(connection, "create_tables.sql")


def populate_tables(connection):
    """Adds the sample data to every table. If any row fails, adds nothing."""
    run_script(connection, "populate_tables.sql")


def run_script(connection, filename):
    """Runs every statement in a file from the sql folder, then commits. Any error triggers a rollback."""
    script = (Path(__file__).parent / "sql" / filename).read_text(encoding="utf-8")
    statements = []
    for statement in script.split(";"):
        # Only blank space follows the last semicolon
        if statement.strip():
            statements.append(statement)
    save_changes(connection, statements)


def save_changes(connection, statements, values=None):
    """Runs the statements with any bind values, then commits. Any error triggers a rollback."""
    try:
        cursor = connection.cursor()
        for statement in statements:
            cursor.execute(statement, values)
        connection.commit()
    except oracledb.Error as error:
        # A dropped connection can't roll back, but Oracle then undoes the changes itself
        with suppress(oracledb.Error):
            connection.rollback()
        raise LibraryError(plain_message(error))


def fetch_records(connection, table):
    """Returns a table's column names and all its records."""
    return run_query(connection, f"SELECT * FROM {table}")


def search_records(connection, table, column, text):
    """Returns a table's column names and the records with the text anywhere in one column."""
    # Oracle treats empty text as NULL, which would match nothing
    if not text:
        return fetch_records(connection, table)

    # INSTR gives the text's position in the value, or 0 if it isn't there.
    # LOWER ignores capital letters, and turns numbers and dates into text.
    sql = f"SELECT * FROM {table} WHERE INSTR(LOWER({column}), LOWER(:1)) > 0"
    return run_query(connection, sql, [text])


def add_record(connection, table, values):
    """Adds a record with the typed values, in column order. They include the ID only for TYPED_ID_TABLES."""
    # One bind variable for each value: :1, :2 and so on
    sql_values = [f":{number}" for number in range(1, len(values) + 1)]
    if table not in TYPED_ID_TABLES:
        # DEFAULT tells Oracle to create the ID, which is always the first column
        sql_values.insert(0, "DEFAULT")
    sql = f"INSERT INTO {table} VALUES ({', '.join(sql_values)})"
    save_changes(connection, [sql], values)


def edit_record(connection, table, columns, record_id, values):
    """Saves new values for every column after the ID. columns is all the table's column names, ID first."""
    # Each column gets its own bind variable: LOAN_ID = :1, AMOUNT = :2 and so on
    changes = [f"{column} = :{number}" for number, column in enumerate(columns[1:], start=1)]
    # The ID's value is sent last, so its bind variable gets the last number
    id_column = columns[0]
    sql = f"UPDATE {table} SET {', '.join(changes)} WHERE {id_column} = :{len(columns)}"
    save_changes(connection, [sql], [*values, record_id])


def delete_record(connection, table, id_column, record_id):
    """Deletes the record with this ID. Oracle refuses if other records link to it."""
    sql = f"DELETE FROM {table} WHERE {id_column} = :1"
    save_changes(connection, [sql], [record_id])


def run_query(connection, sql, values=None):
    """Runs a SELECT statement with any bind values. Returns its column names and its rows."""
    try:
        cursor = connection.cursor()
        cursor.execute(sql, values)
        columns = [column.name for column in cursor.description]
        return columns, cursor.fetchall()
    except oracledb.Error as error:
        raise LibraryError(plain_message(error))


def plain_message(error):
    """Returns the app's explanation of an Oracle error, or Oracle's own message if there isn't one."""
    return PLAIN_MESSAGES.get(error.args[0].full_code, str(error))
