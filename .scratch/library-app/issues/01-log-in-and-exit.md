# 01: Log in and exit

**What to build:** You start the app, type your Oracle username and password, and see the main window once you're connected to the school server. Exit disconnects and closes the app. Later tickets add the other menu buttons and the table list. Covers spec stories 6–10 and 19.

**Blocked by:** None (can start immediately)

**Status:** ready-for-agent

- [x] The password is hidden while typing, and the login is never saved or printed.

Checked by the student, using the school server:

- [ ] A correct login opens the main window. This also confirms the server is Oracle 12c or newer, because the driver refuses older versions.
- [ ] A wrong password shows a clear message and lets you try again.
- [ ] With the VPN off, off campus, the message mentions the TMU VPN.
- [ ] Exit closes the app.
