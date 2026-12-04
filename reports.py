"""The reports in the Query Tables window. Each report's name is matched with its SQL."""

REPORTS = {
    # Which members have items on loan, and which titles do they have?
    # A loan with no end date hasn't been returned.
    "Members with items on loan": """
        SELECT m.Member_ID, m.First_Name, m.Last_Name, md.Title
        FROM Member m, Loan l, Item i, Media md
        WHERE l.End_Date_Time IS NULL
        AND l.Member_ID = m.Member_ID
        AND l.Item_ID = i.Item_ID
        AND i.Media_ID = md.Media_ID
        ORDER BY m.Member_ID ASC
    """,

    # Which members have never been fined?
    # NOT EXISTS keeps a member only if none of their loans has a fine.
    "Members with no fines": """
        SELECT m.Member_ID, m.First_Name, m.Last_Name
        FROM Member m
        WHERE NOT EXISTS
            (SELECT *
            FROM Loan l, Fine f
            WHERE l.Loan_ID = f.Loan_ID
            AND l.Member_ID = m.Member_ID)
    """,

    # Which items have never been loaned?
    # MINUS starts with every item and removes the ones that have a loan.
    "Items never loaned": """
        (SELECT Item_ID, Library_Barcode
        FROM Item)
        MINUS
        (SELECT i.Item_ID, i.Library_Barcode
        FROM Item i, Loan l
        WHERE i.Item_ID = l.Item_ID)
    """,

    # How many fines are there, and what are the lowest, highest and average amounts?
    "Fine summary": """
        SELECT COUNT(*) AS Num_Fines, MIN(Amount), MAX(Amount), AVG(Amount)
        FROM Fine
    """,

    # How many times has each title been loaned? The most-loaned titles come first.
    "Times each title was loaned": """
        SELECT md.Title, COUNT(*) AS Times_Loaned
        FROM Media md, Item i, Loan l
        WHERE md.Media_ID = i.Media_ID
        AND i.Item_ID = l.Item_ID
        GROUP BY md.Title
        ORDER BY Times_Loaned DESC
    """,

    # Which branches have an average fine above the average of all fines?
    # HAVING compares each branch's average with the overall one.
    "Branches with above-average fines": """
        SELECT i.Branch_ID, AVG(f.Amount)
        FROM Fine f, Loan l, Item i
        WHERE f.Loan_ID = l.Loan_ID
        AND l.Item_ID = i.Item_ID
        GROUP BY i.Branch_ID
        HAVING AVG(f.Amount) > (SELECT AVG(Amount) FROM Fine)
    """,

    # Who is waiting for each reserved title, and in what order?
    "Pending reservations in queue order": """
        SELECT M.Title, Mem.First_Name, Mem.Last_Name, R.Queue_Position
        FROM Reservation R
        JOIN Member Mem ON Mem.Member_ID = R.Member_ID
        JOIN Item I ON I.Item_ID = R.Item_ID
        JOIN Media M ON M.Media_ID = I.Media_ID
        WHERE R.Status = 'Pending'
        ORDER BY M.Title, R.Queue_Position
    """,

    # Which member and title is each fine for?
    "Fines with member and title": """
        SELECT Mem.First_Name, Mem.Last_Name, M.Title, F.Amount
        FROM Fine F
        JOIN Loan L ON L.Loan_ID = F.Loan_ID
        JOIN Member Mem ON Mem.Member_ID = L.Member_ID
        JOIN Item I ON I.Item_ID = L.Item_ID
        JOIN Media M ON M.Media_ID = I.Media_ID
    """,

    # Which members have borrowed a movie?
    # DISTINCT lists each name once, however many movies they borrowed.
    "Members who have borrowed a movie": """
        SELECT DISTINCT Mem.First_Name, Mem.Last_Name
        FROM Member Mem
        JOIN Loan L ON L.Member_ID = Mem.Member_ID
        JOIN Item I ON I.Item_ID = L.Item_ID
        JOIN Movie MV ON MV.Media_ID = I.Media_ID
    """,

    # Which members are waiting on a reservation, and for which titles?
    "Members waiting on a reservation": """
        SELECT DISTINCT Mem.First_Name, Mem.Last_Name, M.Title
        FROM Reservation R
        JOIN Member Mem ON Mem.Member_ID = R.Member_ID
        JOIN Item I ON I.Item_ID = R.Item_ID
        JOIN Media M ON M.Media_ID = I.Media_ID
        WHERE R.Status = 'Pending'
    """,
}
