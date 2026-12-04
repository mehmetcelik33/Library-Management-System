import pyodbc

# Ana menüyü gösterme
def show_menu():
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. List all books")
    print("2. Search book")
    print("3. Update book quantity")
    print("4. Exit")
    
# TASK 5 - Bütün kitapları listeleme
def list_books(cursor):

    # Kitapları yazar ve kategori isimleriyle birlikte getirme
    cursor.execute("""
        SELECT Books.book_id, Books.title,
            Authors.author_name,
            Categories.category_name,
            Books.quantity
        FROM Books
        JOIN Authors ON Books.author_id = Authors.author_id
        JOIN Categories ON Books.category_id = Categories.category_id
        ORDER BY Books.book_id ASC
    """)

    # Sorgu sonucundaki bütün kayıtları alma
    books = cursor.fetchall()

    # Kitapları düzenli bir şekilde listeleme
    print("\nBOOK LIST")
    print(f"{'ID':<4} {'Title':<35} {'Author':<22} {'Category':<24} {'Quantity':<8}")
    print("-" * 97)

    for book in books:
        print(f"{book[0]:<4} {book[1]:<35} {book[2]:<22} {book[3]:<24} {book[4]:<8}")


# TASK 6 - Parametreli sorgu ile kitap arama
def search_book(cursor):

    # Kullanıcıdan kitap ismini alma
    title = input("\nEnter book title: ")

    # Parametreli SQL sorgusu
    cursor.execute("""
        SELECT Books.book_id,
            Books.title,
            Authors.author_name,
            Categories.category_name,
            Books.quantity
        FROM Books
        JOIN Authors ON Books.author_id = Authors.author_id
        JOIN Categories ON Books.category_id = Categories.category_id
        WHERE Books.title = ?
    """, (title,))

    # Arama sonuçlarını alma
    results = cursor.fetchall()

    # Kitap bulunduysa bilgilerini gösterme
    if results:
        print("\nSEARCH RESULTS")
        print(f"{'ID':<4} {'Title':<35} {'Author':<22} {'Category':<24} {'Quantity':<8}")
        print("-" * 97)

        for book in results:
            print(f"{book[0]:<4} {book[1]:<35} {book[2]:<22} {book[3]:<24} {book[4]:<8}")
    else:
        print("Book not found!")

    return results

# TASK 7 - Kitap miktarını güncelleme
def update_quantity(cursor, conn):

    # Güncellenecek kitabı arama
    results = search_book(cursor)

    if results:
        print("\nUPDATE BOOK QUANTITY")

        # Kullanıcıdan kitap ID değerini alma
        book_id = int(input("Enter book ID: "))

        # Girilen ID değerini kontrol etme
        for book in results:
            if book[0] == book_id:

                print("Book:", book[1])
                print("Current quantity:", book[4])

                # Eklenecek yeni kopya sayısını alma
                new_copies = int(input("Enter number of new copies: "))

                # Miktarın pozitif olduğunu kontrol etme
                if new_copies > 0:

                    # Kitap miktarını artırma
                    cursor.execute("""
                        UPDATE Books
                        SET quantity = quantity + ?
                        WHERE book_id = ?
                    """, (new_copies, book_id))

                    # Değişikliği kalıcı olarak kaydetme
                    conn.commit()

                    print("Quantity updated successfully!")
                    print("New quantity:", book[4] + new_copies)
                else:
                    print("Invalid quantity!")

                break
        else:
            print("Invalid book ID!")

# TASK 8 - Hata yönetimi için başlangıç değerleri
conn = None
cursor = None
try:
    # TASK 4 - Veritabanı bağlantısı

    # SQL Server veritabanına bağlanma
    conn = pyodbc.connect(
        r"DRIVER={ODBC Driver 18 for SQL Server};"
        r"SERVER=LAPTOP-T93CHA18\SQLEXPRESS01;"
        "DATABASE=Library_TermProject;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    print("Database connection successful!")

    # SQL sorgularını çalıştırmak için cursor oluşturma
    cursor = conn.cursor()

    # Ana menü döngüsü
    while True:
        show_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            list_books(cursor)

        elif choice == "2":
            search_book(cursor)

        elif choice == "3":
            try:
                update_quantity(cursor, conn)
            except ValueError:
                print("Invalid input! Please enter a valid number.")

        elif choice == "4":
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Please try again.")

# TASK 8 - Veritabanı hatalarını yakalama
except pyodbc.Error as e:
    print("Database error:", e)

     # Kaydedilmemiş değişiklikleri geri alma
    if conn is not None:
        conn.rollback()




# Veritabanı kaynaklarını güvenli şekilde kapatma
finally:
    if cursor is not None:
        cursor.close()

    if conn is not None:
        conn.close()
        print("Database connection closed.")