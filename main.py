"""The library app. Shows the login form, then the main window once you're connected."""

import tkinter as tk
from tkinter import messagebox

import database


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
    tk.Button(menu, text="Exit", command=exit_app).pack(side="left")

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


if __name__ == "__main__":
    main()
