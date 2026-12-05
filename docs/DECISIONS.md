# Decisions

Add new decisions at the end. If one replaces an older one, say so in both.

## 1. Use the school's Oracle server

The app connects only to the school server, not a local database. The cost is needing the VPN off campus. The `oracledb` driver doesn't need Oracle Client installed.

## 2. Ask for the login every time

Saving the password in a file would risk committing it to Git, so you type it each time the app starts.

## 3. One screen for all 13 tables

Every table needs the same features, so they share one screen that reads its columns from the database. Thirteen separate screens would mean fixing each bug 13 times and having much more code to explain in the oral evaluation.

## 4. The database creates IDs

This avoids duplicates and saves looking up the next free number. New IDs start at 101 because the sample data already uses low numbers. Book, Movie, Fictional and Non_Fictional reuse their Media record's ID, so you type it.

## 5. Type IDs to link records

You type a member's ID on a loan instead of choosing from a dropdown. Dropdowns would need extra code for each link, and Oracle already rejects IDs that don't exist.

## 6. Split addresses, but keep city with postal code

Assignment 7 splits addresses into street, city and postal code to meet 1NF. We kept `Unit` in Building, which its final list left out, because the sample data uses it.

If postal code always determined city, keeping both in one table would break 3NF. It doesn't: some rural Canadian postal codes cover several communities.

## 7. Make ISBN unique

An ISBN determines a book's author and publisher. If two rows could share an ISBN, the Book table would break 3NF. Making it unique makes it a candidate key, which fixes that.

## 8. Refuse to delete linked records

Deleting a member could also delete their loans and fines automatically, but one click could then wipe out a lot of data. Oracle refuses instead, and the app explains why.

## 9. Ready-made reports instead of an SQL box

Query Tables runs queries already written for Assignments 4 and 5. They're tested and easier to explain than SQL typed during the demo.

## 10. Loans don't record the employee

The Assignment 2 diagram says an employee creates each loan, but the tables in Assignments 3, 6 and 7 don't store it. We followed the tables.
