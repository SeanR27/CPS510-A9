"""Tests for database.py that run without a database. A fake stands in for the Oracle driver."""

import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import oracledb

import database


def oracle_error(code):
    """Returns an Oracle driver error with the given code, such as "ORA-01017"."""
    return oracledb.DatabaseError(SimpleNamespace(full_code=code))


def fake_connection(failing_sql=None, code=None):
    """Returns a fake connection that raises the Oracle error code for SQL containing failing_sql."""
    def execute(sql, values=None):
        """Stands in for the driver's execute."""
        if failing_sql and failing_sql in sql:
            raise oracle_error(code)

    connection = MagicMock()
    connection.cursor.return_value.execute.side_effect = execute
    return connection


def sent_sql(connection):
    """Returns the SQL statements sent to a fake connection, without their comment lines."""
    statements = []
    for call in connection.cursor.return_value.execute.call_args_list:
        sql_lines = []
        for line in call.args[0].splitlines():
            if line and not line.startswith("--"):
                sql_lines.append(line)
        statements.append(" ".join(sql_lines))
    return statements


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


class DropTablesTests(unittest.TestCase):
    """The Drop Tables button."""

    def test_tries_every_table_and_skips_missing_ones(self):
        """All 13 tables are tried, even when none of them exist."""
        connection = fake_connection("DROP TABLE", "ORA-00942")
        database.drop_tables(connection)
        self.assertEqual(len(set(sent_sql(connection))), 13)

    def test_other_errors_are_reported(self):
        """A table that exists but can't be dropped isn't skipped silently."""
        with self.assertRaisesRegex(database.LibraryError, "ORA-00054"):
            database.drop_tables(fake_connection("DROP TABLE Loan", "ORA-00054"))


class CreateTablesTests(unittest.TestCase):
    """The Create Tables button, using the real script."""

    def test_creates_every_table(self):
        """The script has one CREATE TABLE statement for each table, and nothing else."""
        connection = fake_connection()
        database.create_tables(connection)
        created = [statement.split(" (")[0] for statement in sent_sql(connection)]
        self.assertCountEqual(created, [f"CREATE TABLE {table}" for table in database.TABLES])

    def test_existing_tables_are_explained(self):
        """Tables that already exist must be dropped first."""
        with self.assertRaisesRegex(database.LibraryError, "Drop Tables"):
            database.create_tables(fake_connection("CREATE TABLE", "ORA-00955"))


class PopulateTablesTests(unittest.TestCase):
    """The Populate Tables button, using the real script."""

    def test_adds_sample_data_to_every_table_and_commits_once(self):
        """Only INSERT statements are sent, covering all 13 tables."""
        connection = fake_connection()
        database.populate_tables(connection)

        filled = {statement.split(" (")[0] for statement in sent_sql(connection)}
        self.assertEqual(filled, {f"INSERT INTO {table}" for table in database.TABLES})
        connection.commit.assert_called_once()

    def test_failed_row_undoes_everything(self):
        """When a row fails partway, nothing is committed."""
        connection = fake_connection("INSERT INTO Loan", "ORA-02291")
        with self.assertRaises(database.LibraryError):
            database.populate_tables(connection)

        connection.rollback.assert_called_once()
        connection.commit.assert_not_called()

    def test_common_mistakes_are_explained(self):
        """Missing tables and repeated sample data each get a plain message."""
        for code, message in [("ORA-00942", "Create Tables"), ("ORA-00001", "already")]:
            with self.subTest(code=code), self.assertRaisesRegex(database.LibraryError, message):
                database.populate_tables(fake_connection("INSERT", code))

    def test_dropped_connection_is_still_reported(self):
        """A connection too broken to roll back still gives the app's own error."""
        connection = fake_connection("INSERT", "DPY-4011")
        connection.rollback.side_effect = oracle_error("DPY-1001")
        with self.assertRaisesRegex(database.LibraryError, "DPY-4011"):
            database.populate_tables(connection)


class SearchRecordsTests(unittest.TestCase):
    """Searching one column of a table."""

    def test_typed_text_is_sent_separately(self):
        """The typed text is never part of the SQL, so it can't change what the SQL does."""
        connection = fake_connection()
        database.search_records(connection, "Member", "LAST_NAME", "pat' OR 1=1")

        sql, values = connection.cursor.return_value.execute.call_args.args
        self.assertIn("LAST_NAME", sql)
        self.assertNotIn("pat", sql)
        self.assertEqual(values, ["pat' OR 1=1"])

    def test_empty_search_returns_every_record(self):
        """With nothing typed, the records aren't filtered."""
        connection = fake_connection()
        database.search_records(connection, "Member", "LAST_NAME", "")
        self.assertEqual(sent_sql(connection), ["SELECT * FROM Member"])


class AddRecordTests(unittest.TestCase):
    """Adding a record to any table."""

    def test_oracle_creates_the_id(self):
        """The ID is sent as DEFAULT, the typed values are sent separately, and the record is saved."""
        connection = fake_connection()
        database.add_record(connection, "Fine", ["1", "4.50"])

        connection.cursor.return_value.execute.assert_called_once_with(
            "INSERT INTO Fine VALUES (DEFAULT, :1, :2)", ["1", "4.50"]
        )
        connection.commit.assert_called_once()

    def test_typed_media_id_is_used(self):
        """The four tables that reuse a Media ID send the one that was typed."""
        for table in ["Book", "Movie", "Fictional", "Non_Fictional"]:
            with self.subTest(table=table):
                connection = fake_connection()
                database.add_record(connection, table, ["7", "Some text"])
                connection.cursor.return_value.execute.assert_called_once_with(
                    f"INSERT INTO {table} VALUES (:1, :2)", ["7", "Some text"]
                )

    def test_branch_needs_no_values(self):
        """A branch is only an ID, so there's nothing to type."""
        connection = fake_connection()
        database.add_record(connection, "Branch", [])
        self.assertEqual(sent_sql(connection), ["INSERT INTO Branch VALUES (DEFAULT)"])


class EditRecordTests(unittest.TestCase):
    """Editing a record in any table."""

    def test_changes_every_column_except_the_id(self):
        """The ID only finds the record. Its value comes last, to match its place in the SQL."""
        connection = fake_connection()
        database.edit_record(connection, "Fine", ["FINE_ID", "LOAN_ID", "AMOUNT"], "9", ["1", "4.50"])

        connection.cursor.return_value.execute.assert_called_once_with(
            "UPDATE Fine SET LOAN_ID = :1, AMOUNT = :2 WHERE FINE_ID = :3", ["1", "4.50", "9"]
        )
        connection.commit.assert_called_once()


class DeleteRecordTests(unittest.TestCase):
    """Deleting a record from any table."""

    def test_deletes_only_the_record_with_that_id(self):
        """The record is found by its ID, and the change is saved."""
        connection = fake_connection()
        database.delete_record(connection, "Fine", "FINE_ID", "9")

        connection.cursor.return_value.execute.assert_called_once_with(
            "DELETE FROM Fine WHERE FINE_ID = :1", ["9"]
        )
        connection.commit.assert_called_once()


class RefusedChangeTests(unittest.TestCase):
    """Changes that Oracle refuses."""

    def assert_refused(self, change, code, message):
        """Checks that a change failing with the Oracle error code is explained and rolled back."""
        # Every statement contains a space, so every statement fails
        connection = fake_connection(" ", code)
        with self.subTest(code=code):
            with self.assertRaisesRegex(database.LibraryError, message):
                change(connection)
            connection.rollback.assert_called_once()
            connection.commit.assert_not_called()

    def test_refused_add_is_explained_and_rolled_back(self):
        """Each reason Oracle can refuse a new record gets a plain message."""
        def add_fine(connection):
            """Adds any fine."""
            database.add_record(connection, "Fine", ["1", "4.50"])

        self.assert_refused(add_fine, "ORA-02291", "doesn't exist")
        self.assert_refused(add_fine, "ORA-00001", "already")
        self.assert_refused(add_fine, "ORA-01400", "required")
        self.assert_refused(add_fine, "ORA-02290", "negative")
        self.assert_refused(add_fine, "ORA-00942", "Create Tables")

    def test_refused_edit_is_explained_and_rolled_back(self):
        """Oracle has a separate error for clearing a required field."""
        def edit_fine(connection):
            """Edits any fine."""
            database.edit_record(connection, "Fine", ["FINE_ID", "AMOUNT"], "9", [""])

        self.assert_refused(edit_fine, "ORA-01407", "required")

    def test_refused_delete_is_explained_and_rolled_back(self):
        """A record that others link to can't be deleted."""
        def delete_member(connection):
            """Deletes any member."""
            database.delete_record(connection, "Member", "MEMBER_ID", "1")

        self.assert_refused(delete_member, "ORA-02292", "link to it")


class RunQueryTests(unittest.TestCase):
    """Running a report or opening a table."""

    def test_returns_column_names_and_rows(self):
        """The window gets everything it needs to fill its table."""
        connection = fake_connection()
        cursor = connection.cursor.return_value
        cursor.description = [SimpleNamespace(name="TITLE"), SimpleNamespace(name="TIMES_LOANED")]
        cursor.fetchall.return_value = [("Dune", 1)]

        columns, rows = database.run_query(connection, "SELECT")
        self.assertEqual(columns, ["TITLE", "TIMES_LOANED"])
        self.assertEqual(rows, [("Dune", 1)])

    def test_missing_tables_are_explained(self):
        """A query run before the tables exist says to create them."""
        with self.assertRaisesRegex(database.LibraryError, "Create Tables"):
            database.run_query(fake_connection("SELECT", "ORA-00942"), "SELECT")


if __name__ == "__main__":
    unittest.main()
