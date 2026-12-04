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

    def exit_app():
        """Closes the app and disconnects."""
        # The window goes first, so a connection that already dropped can't stop the app from closing
        window.destroy()
        connection.close()

    tk.Button(window, text="Exit", command=exit_app).pack(anchor="nw")
    # The window's X button disconnects too
    window.protocol("WM_DELETE_WINDOW", exit_app)


if __name__ == "__main__":
    main()
