"""The library app. Shows the login form, then the main window once you're connected."""

import tkinter as tk
from tkinter import messagebox

import database
from reports import REPORTS
from table_screen import add_results_table, fill_results, show_table


def main():
    """Opens the app's window on the login form and runs until it closes."""
    window = tk.Tk()
    window.title("Library")
    show_login(window)
    window.mainloop()


def show_login(window):
    """Shows the login form. A correct login replaces it with the main window."""
    form = tk.Frame(window, padx=20, pady=20)
    form.pack()

    tk.Label(form, text="Oracle username").pack()
    username = tk.Entry(form)
    username.pack()

    tk.Label(form, text="Password").pack()
    password = tk.Entry(form, show="*")
    password.pack()

    def log_in():
        """Connects with the typed login, or says why it failed and leaves the form open."""
        try:
            connection = database.connect(username.get(), password.get())
        except database.LibraryError as error:
            messagebox.showerror("Login failed", str(error))
            return
        # Destroying the form also discards the typed password
        form.destroy()
        show_main_window(window, connection)

    tk.Button(form, text="Log in", command=log_in).pack(pady=10)


def show_main_window(window, connection):
    """Shows the main window, which keeps the connection open until exit."""
    window.geometry("900x600")

    def drop_clicked():
        """Drops the tables if the user confirms."""
        if messagebox.askyesno("Drop Tables", "Delete all 13 tables and everything in them?"):
            run_menu_action(database.drop_tables, connection, "The tables were dropped.")

    def create_clicked():
        """Creates the empty tables."""
        run_menu_action(database.create_tables, connection, "The tables were created.")

    def populate_clicked():
        """Adds the sample data."""
        run_menu_action(database.populate_tables, connection, "The sample data was added.")

    def query_clicked():
        """Opens the list of reports."""
        show_reports(window, connection)

    def exit_app():
        """Closes the app and disconnects."""
        # The window goes first, so a connection that already dropped can't stop the app from closing
        window.destroy()
        connection.close()

    menu = tk.Frame(window)
    menu.pack(anchor="nw")
    tk.Button(menu, text="Drop Tables", command=drop_clicked).pack(side="left")
    tk.Button(menu, text="Create Tables", command=create_clicked).pack(side="left")
    tk.Button(menu, text="Populate Tables", command=populate_clicked).pack(side="left")
    tk.Button(menu, text="Query Tables", command=query_clicked).pack(side="left")
    tk.Button(menu, text="Exit", command=exit_app).pack(side="left")

    # exportselection=False keeps the table picked when text is selected somewhere else
    table_list = tk.Listbox(window, exportselection=False)
    table_list.insert("end", *database.TABLES)
    table_list.pack(side="left", fill="y")

    screen = tk.Frame(window)
    screen.pack(side="left", fill="both", expand=True)

    def table_picked(event):
        """Shows the picked table's records."""
        show_table(screen, connection, table_list.get(table_list.curselection()))

    table_list.bind("<<ListboxSelect>>", table_picked)

    # The window's X button disconnects too
    window.protocol("WM_DELETE_WINDOW", exit_app)


def run_menu_action(action, connection, done_message):
    """Runs one of the database functions, then says it finished or why it failed."""
    try:
        action(connection)
    except database.LibraryError as error:
        messagebox.showerror("Library", str(error))
        return
    messagebox.showinfo("Library", done_message)


def show_reports(window, connection):
    """Opens a window listing the reports. Picking one shows its results below the list."""
    report_window = tk.Toplevel(window)
    report_window.title("Reports")
    report_window.geometry("900x600")

    # exportselection=False keeps the report picked when text is selected somewhere else
    report_list = tk.Listbox(report_window, height=len(REPORTS), exportselection=False)
    report_list.insert("end", *REPORTS)
    report_list.pack(fill="x")

    results = add_results_table(report_window)

    def report_picked(event):
        """Runs the picked report and fills the results table, or says why it failed."""
        report_name = report_list.get(report_list.curselection())
        try:
            columns, rows = database.run_query(connection, REPORTS[report_name])
        except database.LibraryError as error:
            # Clear the last report, so its rows aren't left under this one's name
            fill_results(results, [], [])
            messagebox.showerror("Library", str(error), parent=report_window)
            return
        fill_results(results, columns, rows)

    report_list.bind("<<ListboxSelect>>", report_picked)


if __name__ == "__main__":
    main()
