# 02: Drop, create and populate the tables

**What to build:** Three menu buttons rebuild the database from nothing: Drop Tables, Create Tables and Populate Tables. The new tables and sample data include every change listed in the data model. Covers spec stories 1–5 and 11–18.

**Blocked by:** 01 (Log in and exit)

**Status:** ready-for-agent

- [ ] The table and sample data scripts include every item under "Changes from Assignment 3" in the data model.
- [ ] Tests pass for the spec's Drop, Create and Populate behaviours, including rolling back when a row fails.

Checked by the student, using the school server:

- [ ] Drop Tables asks for confirmation first. Choosing no changes nothing.
- [ ] Drop, Create and Populate work twice in a row, and each says when it's finished.
- [ ] Drop Tables works when the tables are already gone.
- [ ] Create Tables says to drop the tables first if they already exist.
- [ ] Populate Tables says to create the tables first if they're missing.
- [ ] Running Populate Tables twice shows a clear message and adds nothing the second time.
