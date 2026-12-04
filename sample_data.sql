USE Library_TermProject;
GO
INSERT INTO Authors (author_name)
VALUES
    ('George Orwell'),
    ('Victor Hugo'),
    ('Franz Kafka'),
    ('Fyodor Dostoyevsky'),
    ('Leo Tolstoy');

 GO

INSERT INTO Categories (category_name)
VALUES
    ('Dystopian'),
    ('Historical Fiction'),
    ('Philosophical Fiction'),
    ('Psychological Fiction'),
    ('Social Fiction'),
    ('Political Fiction');

GO

INSERT INTO Books (title, author_id, category_id, quantity)
VALUES
    ('1984', 1, 1, 5),
    ('Animal Farm', 1, 6, 4),
    ('Burmese Days', 1, 5, 3),

    ('Les Miserables', 2, 5, 5),
    ('The Hunchback of Notre-Dame', 2, 2, 3),
    ('Ninety-Three', 2, 2, 2),

    ('The Metamorphosis', 3, 3, 6),
    ('The Trial', 3, 4, 4),
    ('The Castle', 3, 3, 3),
    ('Amerika', 3, 5, 2),

    ('Crime and Punishment', 4, 4, 5),
    ('The Brothers Karamazov', 4, 3, 4),
    ('The Idiot', 4, 4, 3),
    ('The Gambler', 4, 4, 2),

    ('War and Peace', 5, 2, 4),
    ('Anna Karenina', 5, 5, 5),
    ('The Death of Ivan Ilyich', 5, 3, 3),
    ('Resurrection', 5, 5, 2);
 
 GO

INSERT INTO Members (member_name)
VALUES
    ('Ahmet Yilmaz'),
    ('Mehmet Kaya'),
    ('Ali Demir'),
    ('Ayse Yildiz'),
    ('Zeynep Arslan'),
    ('Eren Aydin'),
    ('Veli Sahin'),
    ('Elif Koc'),
    ('Mustafa Can'),
    ('Emre Celik');
GO

INSERT INTO Loans (book_id, member_id, loan_date, due_date, return_date)
VALUES
    (1, 1, '2026-11-01', '2026-11-15', '2026-11-10'),
    (2, 2, '2026-11-05', '2026-11-19', '2026-11-18'),
    (4, 3, '2026-11-10', '2026-11-24', NULL),
    (7, 4, '2026-11-20', '2026-12-04', NULL),
    (8, 5, '2026-11-22', '2026-12-06', NULL),
    (11, 6, '2026-11-12', '2026-11-26', '2026-11-25'),
    (13, 7, '2026-11-15', '2026-11-29', NULL),
    (15, 8, '2026-11-25', '2026-12-09', NULL),
    (16, 9, '2026-11-26', '2026-12-10', NULL),
    (18, 10, '2026-11-08', '2026-11-22', '2026-11-20');

   