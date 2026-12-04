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

# What the app says for each Oracle error it explains in its own words
PLAIN_MESSAGES = {
    "ORA-01017": "Wrong username or password.",
    "ORA-00001": "Nothing was saved, because that ID or unique value is already in the database.",
    "ORA-00942": "The tables haven't been created yet. Use Create Tables first.",
    "ORA-00955": "The tables already exist. Use Drop Tables first.",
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
    try:
        cursor = connection.cursor()
        for statement in script.split(";"):
            # Only blank space follows the last semicolon
            if statement.strip():
                cursor.execute(statement)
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
