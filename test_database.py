"""Tests for database.py that run without a database. A fake stands in for the Oracle driver."""

import unittest
from types import SimpleNamespace
from unittest.mock import patch

import oracledb

import database


def oracle_error(code):
    """Returns an Oracle driver error with the given code, such as "ORA-01017"."""
    return oracledb.DatabaseError(SimpleNamespace(full_code=code))


class ConnectTests(unittest.TestCase):
    """Logging in to the school server."""

    def login_message(self, driver_error):
        """Returns the message shown when the driver raises driver_error during a login."""
        with patch("oracledb.connect", side_effect=driver_error):
            with self.assertRaises(database.LibraryError) as caught:
                database.connect("student", "secret")
        return str(caught.exception)

    def test_wrong_password_is_explained(self):
        """A wrong password gets its own plain message."""
        self.assertEqual(self.login_message(oracle_error("ORA-01017")), "Wrong username or password.")

    def test_unreachable_server_mentions_the_vpn(self):
        """Every kind of connection failure mentions the VPN."""
        # The driver raises a plain OSError when it can't find the server's address
        for driver_error in [oracle_error("DPY-6005"), oracle_error("DPY-4011"), OSError()]:
            with self.subTest(driver_error=driver_error):
                self.assertIn("TMU VPN", self.login_message(driver_error))

    def test_other_errors_show_oracles_message(self):
        """Oracle's own message is shown, even beside the VPN hint, which may not be the real cause."""
        for code in ["ORA-28000", "DPY-6005"]:
            with self.subTest(code=code):
                self.assertIn(code, self.login_message(oracle_error(code)))

    def test_blank_login_is_explained(self):
        """A blank username or password is refused before connecting."""
        for username, password in [("", "secret"), ("student", "")]:
            with self.subTest(username=username), patch("oracledb.connect"):
                with self.assertRaisesRegex(database.LibraryError, "Enter your username and password"):
                    database.connect(username, password)

    def test_correct_login_returns_the_connection(self):
        """A correct login returns the open connection, with its date format set."""
        with patch("oracledb.connect") as driver_connect:
            connection = database.connect("student", "secret")

        self.assertIs(connection, driver_connect.return_value)
        sql = connection.cursor.return_value.execute.call_args.args[0]
        self.assertIn("NLS_DATE_FORMAT", sql)
        self.assertIn("NLS_TIMESTAMP_FORMAT", sql)


if __name__ == "__main__":
    unittest.main()
