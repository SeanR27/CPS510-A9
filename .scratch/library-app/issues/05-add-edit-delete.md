# 05: Add, edit and delete records

**What to build:** The table screen gets Add, Edit and Delete buttons that work for every table. The list refreshes after each change, and refused changes are explained in plain words. Covers spec stories 37–48.

**Blocked by:** 04 (View and search any table)

**Status:** ready-for-agent

- [ ] Tests show that Oracle creates the ID for new records, except in Book, Movie, Fictional and Non_Fictional.
- [ ] Tests cover each case under "Error messages" in the spec, and a failed change is rolled back.

Checked by the student, using the school server:

- [ ] You can add and delete a record in every table, and edit one in every table except Branch.
- [ ] The edit form starts with the current values, and the ID can't be changed.
- [ ] Dates can be edited without retyping them in another format.
- [ ] Optional fields can be left blank.
- [ ] Deleting a member who has loans is refused with a clear message, and the app keeps running.
- [ ] Setting a loan's end date removes it from the "Members with items on loan" report, if ticket 03 is done.
