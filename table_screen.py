"""The one screen all 13 tables share. It gets its columns from the query results. Reports use its results table too."""

import tkinter as tk
from tkinter import messagebox, ttk

import database


def show_table(screen, connection, table):
    """Fills the screen with a table's records and its search, add, edit and delete controls, replacing the last table."""
    for widget in screen.winfo_children():
        widget.destroy()

    try:
        columns, rows = database.fetch_records(connection, table)
    except database.LibraryError as error:
        messagebox.showerror("Library", str(error))
        return

    # Every table's first column is its ID
    id_column = columns[0]
    columns_after_id = columns[1:]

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

    def picked_record():
        """Returns the picked record's values as text, or None after asking the user to pick one."""
        selection = results.selection()
        if not selection:
            messagebox.showinfo("Library", "Click a record in the list first.")
            return None
        # results.item() would turn text such as "007" into the number 7
        return [results.set(selection[0], column) for column in columns]

    def add_clicked():
        """Opens an empty form for a new record."""
        # Oracle creates the ID, except in the tables where you type it
        form_columns = columns if table in database.TYPED_ID_TABLES else columns_after_id

        def save_new_record(values):
            """Adds the record and refreshes the list."""
            database.add_record(connection, table, values)
            show_table(screen, connection, table)

        show_form(f"Add {table}", form_columns, [""] * len(form_columns), save_new_record)

    def edit_clicked():
        """Opens a form with the picked record's values. The ID isn't in the form, so it can't change."""
        record = picked_record()
        if record is None:
            return
        record_id = record[0]
        values_after_id = record[1:]

        def save_edited_record(values):
            """Saves the new values and refreshes the list."""
            database.edit_record(connection, table, columns, record_id, values)
            show_table(screen, connection, table)

        show_form(f"Edit {table} {record_id}", columns_after_id, values_after_id, save_edited_record)

    def delete_clicked():
        """Deletes the picked record and refreshes the list, or says why it was refused."""
        record = picked_record()
        if record is None:
            return
        record_id = record[0]

        try:
            database.delete_record(connection, table, id_column, record_id)
        except database.LibraryError as error:
            messagebox.showerror("Library", str(error))
            return
        show_table(screen, connection, table)

    tk.Button(search_bar, text="Search", command=search_clicked).pack(side="left")
    tk.Button(search_bar, text="Add", command=add_clicked).pack(side="left")
    # Branch has only an ID, so there's nothing to edit
    if columns_after_id:
        tk.Button(search_bar, text="Edit", command=edit_clicked).pack(side="left")
    tk.Button(search_bar, text="Delete", command=delete_clicked).pack(side="left")


def show_form(title, columns, values, save):
    """Opens a form with a field for each column, filled with values. Its Save button calls save with the typed text."""
    form = tk.Toplevel(padx=20, pady=20)
    form.title(title)
    # Block the main window, so another table can't be opened while this form is still for the last one
    form.grab_set()

    fields = []
    for column, value in zip(columns, values):
        tk.Label(form, text=column).pack()
        field = tk.Entry(form, width=40)
        field.insert(0, value)
        field.pack()
        fields.append(field)

    def save_clicked():
        """Saves and closes the form, or says why it was refused and leaves the form open."""
        try:
            save([field.get() for field in fields])
        except database.LibraryError as error:
            messagebox.showerror("Library", str(error), parent=form)
            return
        form.destroy()

    tk.Button(form, text="Save", command=save_clicked).pack(pady=10)


def add_results_table(parent):
    """Adds an empty results table with a sideways scrollbar, and returns it."""
    # show="headings" hides the extra first column, which is only for tree-shaped data.
    # selectmode="browse" lets you pick only one row, because Edit and Delete work on one record.
    results = ttk.Treeview(parent, show="headings", selectmode="browse")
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
