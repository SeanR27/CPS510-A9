-- ============================================================
-- Library database: sample data population script (Oracle SQL)
-- Insert order respects foreign key dependencies.
-- ============================================================

-- ---------- Branch ----------
INSERT INTO Branch (Branch_ID) VALUES (1);
INSERT INTO Branch (Branch_ID) VALUES (2);
INSERT INTO Branch (Branch_ID) VALUES (3);

-- ---------- Building ----------
INSERT INTO Building (Building_ID, Branch_ID, Street_Address, City, Postal_Code, Unit) VALUES (1, 1, '301 Main Street', 'Toronto', 'M4C 4X7', NULL);
INSERT INTO Building (Building_ID, Branch_ID, Street_Address, City, Postal_Code, Unit) VALUES (2, 1, '305 Main Street', 'Toronto', 'M4C 4X7', 'Annex');
INSERT INTO Building (Building_ID, Branch_ID, Street_Address, City, Postal_Code, Unit) VALUES (3, 2, '88 Lakeshore Road', 'Mississauga', 'L5G 1C9', 'Unit 2');
INSERT INTO Building (Building_ID, Branch_ID, Street_Address, City, Postal_Code, Unit) VALUES (4, 3, '1200 Maple Avenue', 'Milton', 'L9T 2X5', NULL);

-- ---------- Media (books 1-12, movies 13-16) ----------
INSERT INTO Media (Media_ID, Title) VALUES (1,  'The Hobbit');
INSERT INTO Media (Media_ID, Title) VALUES (2,  '1984');
INSERT INTO Media (Media_ID, Title) VALUES (3,  'Pride and Prejudice');
INSERT INTO Media (Media_ID, Title) VALUES (4,  'Dune');
INSERT INTO Media (Media_ID, Title) VALUES (5,  'The Girl with the Dragon Tattoo');
INSERT INTO Media (Media_ID, Title) VALUES (6,  'Beloved');
INSERT INTO Media (Media_ID, Title) VALUES (7,  'A Brief History of Time');
INSERT INTO Media (Media_ID, Title) VALUES (8,  'Sapiens: A Brief History of Humankind');
INSERT INTO Media (Media_ID, Title) VALUES (9,  'The Immortal Life of Henrietta Lacks');
INSERT INTO Media (Media_ID, Title) VALUES (10, 'Cosmos');
INSERT INTO Media (Media_ID, Title) VALUES (11, 'Educated');
INSERT INTO Media (Media_ID, Title) VALUES (12, 'Silent Spring');
INSERT INTO Media (Media_ID, Title) VALUES (13, 'Inception');
INSERT INTO Media (Media_ID, Title) VALUES (14, 'Parasite');
INSERT INTO Media (Media_ID, Title) VALUES (15, 'The Godfather');
INSERT INTO Media (Media_ID, Title) VALUES (16, 'Spirited Away');

-- ---------- Book ----------
INSERT INTO Book (Media_ID, Author, Publisher, ISBN, Copyright_Year) VALUES (1,  'J.R.R. Tolkien',        'Allen & Unwin',      '9780261102217', 1937);
INSERT INTO Book (Media_ID, Author, Publisher, ISBN, Copyright_Year) VALUES (2,  'George Orwell',         'Secker & Warburg',   '9780451524935', 1949);
INSERT INTO Book (Media_ID, Author, Publisher, ISBN, Copyright_Year) VALUES (3,  'Jane Austen',           'T. Egerton',         '9780141439518', 1813);
INSERT INTO Book (Media_ID, Author, Publisher, ISBN, Copyright_Year) VALUES (4,  'Frank Herbert',        'Chilton Books',      '9780441013593', 1965);
INSERT INTO Book (Media_ID, Author, Publisher, ISBN, Copyright_Year) VALUES (5,  'Stieg Larsson',        'Norstedts',          '9780307454546', 2005);
INSERT INTO Book (Media_ID, Author, Publisher, ISBN, Copyright_Year) VALUES (6,  'Toni Morrison',        'Alfred A. Knopf',    '9781400033416', 1987);
INSERT INTO Book (Media_ID, Author, Publisher, ISBN, Copyright_Year) VALUES (7,  'Stephen Hawking',      'Bantam Books',       '9780553380163', 1988);
INSERT INTO Book (Media_ID, Author, Publisher, ISBN, Copyright_Year) VALUES (8,  'Yuval Noah Harari',    'Harvill Secker',     '9780062316097', 2011);
INSERT INTO Book (Media_ID, Author, Publisher, ISBN, Copyright_Year) VALUES (9,  'Rebecca Skloot',       'Crown Publishers',   '9781400052172', 2010);
INSERT INTO Book (Media_ID, Author, Publisher, ISBN, Copyright_Year) VALUES (10, 'Carl Sagan',           'Random House',       '9780345539434', 1980);
INSERT INTO Book (Media_ID, Author, Publisher, ISBN, Copyright_Year) VALUES (11, 'Tara Westover',        'Random House',       '9780399590504', 2018);
INSERT INTO Book (Media_ID, Author, Publisher, ISBN, Copyright_Year) VALUES (12, 'Rachel Carson',        'Houghton Mifflin',   '9780618249060', 1962);

-- ---------- Movie ----------
INSERT INTO Movie (Media_ID, Director, Release_Year) VALUES (13, 'Christopher Nolan',     2010);
INSERT INTO Movie (Media_ID, Director, Release_Year) VALUES (14, 'Bong Joon-ho',          2019);
INSERT INTO Movie (Media_ID, Director, Release_Year) VALUES (15, 'Francis Ford Coppola',  1972);
INSERT INTO Movie (Media_ID, Director, Release_Year) VALUES (16, 'Hayao Miyazaki',        2001);

-- ---------- Fictional (books 1-6) ----------
INSERT INTO Fictional (Media_ID, Genre) VALUES (1, 'Fantasy');
INSERT INTO Fictional (Media_ID, Genre) VALUES (2, 'Dystopian');
INSERT INTO Fictional (Media_ID, Genre) VALUES (3, 'Romance');
INSERT INTO Fictional (Media_ID, Genre) VALUES (4, 'Science Fiction');
INSERT INTO Fictional (Media_ID, Genre) VALUES (5, 'Mystery');
INSERT INTO Fictional (Media_ID, Genre) VALUES (6, 'Historical Fiction');

-- ---------- Non_Fictional (books 7-12) ----------
INSERT INTO Non_Fictional (Media_ID, Dewey_Decimal) VALUES (7,  '523.1');
INSERT INTO Non_Fictional (Media_ID, Dewey_Decimal) VALUES (8,  '909');
INSERT INTO Non_Fictional (Media_ID, Dewey_Decimal) VALUES (9,  '616.027');
INSERT INTO Non_Fictional (Media_ID, Dewey_Decimal) VALUES (10, '520');
INSERT INTO Non_Fictional (Media_ID, Dewey_Decimal) VALUES (11, '371.8');
INSERT INTO Non_Fictional (Media_ID, Dewey_Decimal) VALUES (12, '632.95');

-- ---------- Item (physical copies) ----------
INSERT INTO Item (Item_ID, Media_ID, Library_Barcode, Branch_ID) VALUES (1,  1,  'LIB-000001', 1);
INSERT INTO Item (Item_ID, Media_ID, Library_Barcode, Branch_ID) VALUES (2,  1,  'LIB-000002', 2);
INSERT INTO Item (Item_ID, Media_ID, Library_Barcode, Branch_ID) VALUES (3,  2,  'LIB-000003', 1);
INSERT INTO Item (Item_ID, Media_ID, Library_Barcode, Branch_ID) VALUES (4,  3,  'LIB-000004', 2);
INSERT INTO Item (Item_ID, Media_ID, Library_Barcode, Branch_ID) VALUES (5,  4,  'LIB-000005', 3);
INSERT INTO Item (Item_ID, Media_ID, Library_Barcode, Branch_ID) VALUES (6,  5,  'LIB-000006', 1);
INSERT INTO Item (Item_ID, Media_ID, Library_Barcode, Branch_ID) VALUES (7,  6,  'LIB-000007', 2);
INSERT INTO Item (Item_ID, Media_ID, Library_Barcode, Branch_ID) VALUES (8,  7,  'LIB-000008', 1);
INSERT INTO Item (Item_ID, Media_ID, Library_Barcode, Branch_ID) VALUES (9,  8,  'LIB-000009', 3);
INSERT INTO Item (Item_ID, Media_ID, Library_Barcode, Branch_ID) VALUES (10, 8,  'LIB-000010', 1);
INSERT INTO Item (Item_ID, Media_ID, Library_Barcode, Branch_ID) VALUES (11, 9,  'LIB-000011', 2);
INSERT INTO Item (Item_ID, Media_ID, Library_Barcode, Branch_ID) VALUES (12, 10, 'LIB-000012', 3);
INSERT INTO Item (Item_ID, Media_ID, Library_Barcode, Branch_ID) VALUES (13, 11, 'LIB-000013', 1);
INSERT INTO Item (Item_ID, Media_ID, Library_Barcode, Branch_ID) VALUES (14, 12, 'LIB-000014', 2);
INSERT INTO Item (Item_ID, Media_ID, Library_Barcode, Branch_ID) VALUES (15, 13, 'LIB-000015', 1);
INSERT INTO Item (Item_ID, Media_ID, Library_Barcode, Branch_ID) VALUES (16, 13, 'LIB-000016', 3);
INSERT INTO Item (Item_ID, Media_ID, Library_Barcode, Branch_ID) VALUES (17, 14, 'LIB-000017', 2);
INSERT INTO Item (Item_ID, Media_ID, Library_Barcode, Branch_ID) VALUES (18, 15, 'LIB-000018', 1);
INSERT INTO Item (Item_ID, Media_ID, Library_Barcode, Branch_ID) VALUES (19, 15, 'LIB-000019', 3);
INSERT INTO Item (Item_ID, Media_ID, Library_Barcode, Branch_ID) VALUES (20, 16, 'LIB-000020', 2);

-- ---------- Member ----------
INSERT INTO Member (Member_ID, First_Name, Last_Name, Date_Joined, Phone_Number, Street_Address, City, Postal_Code, Email_Address) VALUES (1,  'Olivia',  'Bennett',  DATE '2019-02-11', '416-555-0101', '12 Elm Street',        'Toronto',     'M5G 1H1', 'olivia.bennett@example.com');
INSERT INTO Member (Member_ID, First_Name, Last_Name, Date_Joined, Phone_Number, Street_Address, City, Postal_Code, Email_Address) VALUES (2,  'Liam',    'Nguyen',   DATE '2020-06-23', '416-555-0102', '45 Oak Avenue',        'Toronto',     'M4E 2R3', 'liam.nguyen@example.com');
INSERT INTO Member (Member_ID, First_Name, Last_Name, Date_Joined, Phone_Number, Street_Address, City, Postal_Code, Email_Address) VALUES (3,  'Sophia',  'Patel',    DATE '2021-01-15', '905-555-0103', '78 Pine Crescent',     'Mississauga', 'L5H 3K2', 'sophia.patel@example.com');
INSERT INTO Member (Member_ID, First_Name, Last_Name, Date_Joined, Phone_Number, Street_Address, City, Postal_Code, Email_Address) VALUES (4,  'Noah',    'Fischer',  DATE '2021-09-02', '905-555-0104', '9 Birch Lane',         'Milton',      'L9T 4B6', 'noah.fischer@example.com');
INSERT INTO Member (Member_ID, First_Name, Last_Name, Date_Joined, Phone_Number, Street_Address, City, Postal_Code, Email_Address) VALUES (5,  'Emma',    'Dubois',   DATE '2022-03-30', '647-555-0105', '210 Cedar Road',       'Toronto',     'M6K 1P8', 'emma.dubois@example.com');
INSERT INTO Member (Member_ID, First_Name, Last_Name, Date_Joined, Phone_Number, Street_Address, City, Postal_Code, Email_Address) VALUES (6,  'Mason',   'Okafor',   DATE '2022-11-18', '647-555-0106', '33 Willow Way',        'Mississauga', 'L5M 2T4', 'mason.okafor@example.com');
INSERT INTO Member (Member_ID, First_Name, Last_Name, Date_Joined, Phone_Number, Street_Address, City, Postal_Code, Email_Address) VALUES (7,  'Ava',     'Kowalski', DATE '2023-05-07', '416-555-0107', '67 Maple Drive',       'Toronto',     'M4W 3E5', 'ava.kowalski@example.com');
INSERT INTO Member (Member_ID, First_Name, Last_Name, Date_Joined, Phone_Number, Street_Address, City, Postal_Code, Email_Address) VALUES (8,  'Ethan',   'Singh',    DATE '2024-01-21', '905-555-0108', '5 Spruce Court',       'Milton',      'L9T 6N1', 'ethan.singh@example.com');
INSERT INTO Member (Member_ID, First_Name, Last_Name, Date_Joined, Phone_Number, Street_Address, City, Postal_Code, Email_Address) VALUES (9,  'Isabella','Moreau',   DATE '2025-04-12', NULL,           '150 Aspen Boulevard',  'Mississauga', 'L5B 4G7', 'isabella.moreau@example.com');
INSERT INTO Member (Member_ID, First_Name, Last_Name, Date_Joined, Phone_Number, Street_Address, City, Postal_Code, Email_Address) VALUES (10, 'Lucas',   'Tremblay', DATE '2026-02-03', '647-555-0110', NULL,                   NULL,          NULL,      'lucas.tremblay@example.com');

-- ---------- Employee ----------
INSERT INTO Employee (Employee_ID, First_Name, Last_Name, Position, Branch_ID) VALUES (1, 'Margaret', 'Hughes',   'Branch Manager',   1);
INSERT INTO Employee (Employee_ID, First_Name, Last_Name, Position, Branch_ID) VALUES (2, 'Daniel',   'Kim',      'Librarian',        1);
INSERT INTO Employee (Employee_ID, First_Name, Last_Name, Position, Branch_ID) VALUES (3, 'Priya',    'Sharma',   'Branch Manager',   2);
INSERT INTO Employee (Employee_ID, First_Name, Last_Name, Position, Branch_ID) VALUES (4, 'Tomas',    'Alvarez',  'Library Assistant',2);
INSERT INTO Employee (Employee_ID, First_Name, Last_Name, Position, Branch_ID) VALUES (5, 'Hannah',   'Clarke',   'Branch Manager',   3);
INSERT INTO Employee (Employee_ID, First_Name, Last_Name, Position, Branch_ID) VALUES (6, 'Yusuf',    'Rahman',   'Librarian',        3);

-- ---------- Loan ----------
-- Loans 1-10 are returned, and loans 11-15 are still active (End_Date_Time NULL).
INSERT INTO Loan (Loan_ID, Item_ID, Member_ID, Start_Date_Time, End_Date_Time) VALUES (1,  1,  1,  TIMESTAMP '2026-08-01 10:15:00', TIMESTAMP '2026-08-20 14:30:00');
INSERT INTO Loan (Loan_ID, Item_ID, Member_ID, Start_Date_Time, End_Date_Time) VALUES (2,  3,  2,  TIMESTAMP '2026-08-05 11:00:00', TIMESTAMP '2026-08-18 16:45:00');
INSERT INTO Loan (Loan_ID, Item_ID, Member_ID, Start_Date_Time, End_Date_Time) VALUES (3,  8,  3,  TIMESTAMP '2026-08-10 09:30:00', TIMESTAMP '2026-09-12 13:20:00');
INSERT INTO Loan (Loan_ID, Item_ID, Member_ID, Start_Date_Time, End_Date_Time) VALUES (4,  15, 4,  TIMESTAMP '2026-08-15 15:00:00', TIMESTAMP '2026-08-22 12:10:00');
INSERT INTO Loan (Loan_ID, Item_ID, Member_ID, Start_Date_Time, End_Date_Time) VALUES (5,  2,  5,  TIMESTAMP '2026-09-01 10:00:00', TIMESTAMP '2026-09-25 17:05:00');
INSERT INTO Loan (Loan_ID, Item_ID, Member_ID, Start_Date_Time, End_Date_Time) VALUES (6,  11, 6,  TIMESTAMP '2026-09-03 14:20:00', TIMESTAMP '2026-09-30 11:40:00');
INSERT INTO Loan (Loan_ID, Item_ID, Member_ID, Start_Date_Time, End_Date_Time) VALUES (7,  17, 7,  TIMESTAMP '2026-09-05 13:00:00', TIMESTAMP '2026-09-12 10:25:00');
INSERT INTO Loan (Loan_ID, Item_ID, Member_ID, Start_Date_Time, End_Date_Time) VALUES (8,  6,  8,  TIMESTAMP '2026-09-10 16:30:00', TIMESTAMP '2026-10-01 09:50:00');
INSERT INTO Loan (Loan_ID, Item_ID, Member_ID, Start_Date_Time, End_Date_Time) VALUES (9,  13, 9,  TIMESTAMP '2026-09-12 12:15:00', TIMESTAMP '2026-10-02 15:35:00');
INSERT INTO Loan (Loan_ID, Item_ID, Member_ID, Start_Date_Time, End_Date_Time) VALUES (10, 20, 10, TIMESTAMP '2026-09-15 17:00:00', TIMESTAMP '2026-09-29 18:10:00');
INSERT INTO Loan (Loan_ID, Item_ID, Member_ID, Start_Date_Time, End_Date_Time) VALUES (11, 2,  1,  TIMESTAMP '2026-09-28 10:00:00', NULL);
INSERT INTO Loan (Loan_ID, Item_ID, Member_ID, Start_Date_Time, End_Date_Time) VALUES (12, 5,  2,  TIMESTAMP '2026-09-30 09:00:00', NULL);
INSERT INTO Loan (Loan_ID, Item_ID, Member_ID, Start_Date_Time, End_Date_Time) VALUES (13, 9,  3,  TIMESTAMP '2026-10-01 14:45:00', NULL);
INSERT INTO Loan (Loan_ID, Item_ID, Member_ID, Start_Date_Time, End_Date_Time) VALUES (14, 15, 5,  TIMESTAMP '2026-10-03 11:30:00', NULL);
INSERT INTO Loan (Loan_ID, Item_ID, Member_ID, Start_Date_Time, End_Date_Time) VALUES (15, 18, 6,  TIMESTAMP '2026-10-05 16:00:00', NULL);

-- ---------- Reservation ----------
INSERT INTO Reservation (Reservation_ID, Member_ID, Item_ID, Date_Time, Status, Queue_Position, Fulfilled_Date_Time) VALUES (1, 4,  2,  TIMESTAMP '2026-10-01 10:00:00', 'Pending',   1,    NULL);
INSERT INTO Reservation (Reservation_ID, Member_ID, Item_ID, Date_Time, Status, Queue_Position, Fulfilled_Date_Time) VALUES (2, 7,  2,  TIMESTAMP '2026-10-03 13:15:00', 'Pending',   2,    NULL);
INSERT INTO Reservation (Reservation_ID, Member_ID, Item_ID, Date_Time, Status, Queue_Position, Fulfilled_Date_Time) VALUES (3, 8,  5,  TIMESTAMP '2026-10-02 09:40:00', 'Pending',   1,    NULL);
INSERT INTO Reservation (Reservation_ID, Member_ID, Item_ID, Date_Time, Status, Queue_Position, Fulfilled_Date_Time) VALUES (4, 9,  15, TIMESTAMP '2026-10-04 18:20:00', 'Pending',   1,    NULL);
INSERT INTO Reservation (Reservation_ID, Member_ID, Item_ID, Date_Time, Status, Queue_Position, Fulfilled_Date_Time) VALUES (5, 1,  2,  TIMESTAMP '2026-09-20 12:00:00', 'Fulfilled', NULL, TIMESTAMP '2026-09-28 09:30:00');
INSERT INTO Reservation (Reservation_ID, Member_ID, Item_ID, Date_Time, Status, Queue_Position, Fulfilled_Date_Time) VALUES (6, 2,  5,  TIMESTAMP '2026-09-25 15:10:00', 'Fulfilled', NULL, TIMESTAMP '2026-09-30 08:45:00');
INSERT INTO Reservation (Reservation_ID, Member_ID, Item_ID, Date_Time, Status, Queue_Position, Fulfilled_Date_Time) VALUES (7, 6,  9,  TIMESTAMP '2026-09-22 11:55:00', 'Cancelled', NULL, NULL);
INSERT INTO Reservation (Reservation_ID, Member_ID, Item_ID, Date_Time, Status, Queue_Position, Fulfilled_Date_Time) VALUES (8, 10, 18, TIMESTAMP '2026-10-03 20:05:00', 'Cancelled', NULL, NULL);

-- ---------- Fine ----------
INSERT INTO Fine (Fine_ID, Loan_ID, Amount) VALUES (1, 3,  12.50);
INSERT INTO Fine (Fine_ID, Loan_ID, Amount) VALUES (2, 5,  4.00);
INSERT INTO Fine (Fine_ID, Loan_ID, Amount) VALUES (3, 6,  8.00);
INSERT INTO Fine (Fine_ID, Loan_ID, Amount) VALUES (4, 10, 3.50);
