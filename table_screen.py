"""The one screen all 13 tables share. It gets its columns from the query results. Reports use its results table too."""

import tkinter as tk
from tkinter import messagebox, ttk

import database


def show_table(screen, connection, table):
    """Fills the screen with a table's records and a search bar, replacing the last table."""
    for widget in screen.winfo_children():
        widget.destroy()

    try:
        columns, rows = database.fetch_records(connection, table)
    except database.LibraryError as error:
        messagebox.showerror("Library", str(error))
        return

    search_bar = tk.Frame(screen)
    search_bar.pack(anchor="w")
    column_picker = ttk.Combobox(search_bar, values=columns, state="readonly")
    column_picker.current(0)
    column_picker.pack(side="left")
    search_text = tk.Entry(search_bar)
    search_text.pack(side="left")

    results = add_results_table(screen)
    fill_results(results, columns, rows)

    def search_clicked():
        """Shows only the records that match the search, or says why it failed."""
        try:
            columns, rows = database.search_records(connection, table, column_picker.get(), search_text.get())
        except database.LibraryError as error:
            messagebox.showerror("Library", str(error))
            return
        fill_results(results, columns, rows)

    tk.Button(search_bar, text="Search", command=search_clicked).pack(side="left")


def add_results_table(parent):
    """Adds an empty results table with a sideways scrollbar, and returns it."""
    # show="headings" hides the extra first column, which is only for tree-shaped data
    results = ttk.Treeview(parent, show="headings")
    scrollbar = tk.Scrollbar(parent, orient="horizontal", command=results.xview)
    results.configure(xscrollcommand=scrollbar.set)

    # The scrollbar is packed first so a tall table can't push it off the window
    scrollbar.pack(side="bottom", fill="x")
    results.pack(fill="both", expand=True)
    return results


def fill_results(results, columns, rows):
    """Replaces what a results table shows with these columns and rows."""
    results.delete(*results.get_children())

    results["columns"] = columns
    for column in columns:
        results.heading(column, text=column)
        # Wide enough for the longest title in the sample data. Without minwidth, columns shrink to fit the window.
        results.column(column, width=220, minwidth=220)

    for row in rows:
        values = []
        for value in row:
            # The driver returns None for a blank field, which would show as the word "None"
            values.append("" if value is None else value)
        results.insert("", "end", values=values)
