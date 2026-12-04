CREATE DATABASE Library_TermProject;
GO

USE Library_TermProject;
GO
CREATE TABLE Authors (
    author_id INT IDENTITY(1,1),
    author_name VARCHAR(100) NOT NULL,

    PRIMARY KEY (author_id)
);
GO

CREATE TABLE Categories (
    category_id INT IDENTITY(1,1),
    category_name VARCHAR(50) NOT NULL UNIQUE,

    PRIMARY KEY (category_id)
);
GO

CREATE TABLE Books (
    book_id INT IDENTITY(1,1),
    title VARCHAR(150) NOT NULL,
    author_id INT NOT NULL,
    category_id INT NOT NULL,
    quantity INT NOT NULL DEFAULT 1,

    PRIMARY KEY (book_id),
    FOREIGN KEY (author_id) REFERENCES Authors(author_id),
    FOREIGN KEY (category_id) REFERENCES Categories(category_id),
    CHECK (quantity >= 0)
);
GO

CREATE TABLE Members (
    member_id INT IDENTITY(1,1),
    member_name VARCHAR(100) NOT NULL,

    PRIMARY KEY (member_id)
);

GO

CREATE TABLE Loans (
    loan_id INT IDENTITY(1,1),
    book_id INT NOT NULL,
    member_id INT NOT NULL,
    loan_date DATE NOT NULL,
    due_date DATE NOT NULL,
    return_date DATE,

    PRIMARY KEY (loan_id),
    FOREIGN KEY (book_id) REFERENCES Books(book_id),
    FOREIGN KEY (member_id) REFERENCES Members(member_id),
    CHECK (due_date >= loan_date),
    CHECK (return_date >= loan_date)
);
