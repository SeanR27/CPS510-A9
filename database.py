"""Connects to the library database and runs all its SQL. No other app file uses the Oracle driver."""

import oracledb

SERVER = "orsrv1.cs.torontomu.ca:1521/orcldb"
UNREACHABLE = "Can't reach the school server. If you're off campus, check that the TMU VPN is on."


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
        if code == "ORA-01017":
            raise LibraryError("Wrong username or password.")
        # DPY-6005: couldn't connect. DPY-4011: the network cut the connection off.
        # Oracle's message is included because the cause can also be the server, such as a version too old.
        if code in ("DPY-6005", "DPY-4011"):
            raise LibraryError(f"{UNREACHABLE}\n\n{error}")
        # Anything else: show Oracle's own message
        raise LibraryError(str(error))
