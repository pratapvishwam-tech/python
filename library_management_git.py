# Library Management System
# Collaborative Python Project - Milestone 1
# Team Members:
# 1. Vishwam Pratap - S26CSEU1764
# 2. Priyanshu Shukla - S26CSEU1757

available_books = [
    "Python Programming",
    "Introduction to Computers",
    "Data Structures",
    "Digital Design",
    "Mathematics for Engineers",
    "Computer Networks",
    "Database Concepts",
    "Operating Systems"
]

issued_books = []

while True:
    print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
    print("1. Display Available Books")
    print("2. Search for a Book")
    print("3. Issue a Book")
    print("4. Return a Book")
    print("5. Display Issued Books")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        print("\n--- Available Books ---")

        if len(available_books) == 0:
            print("No books are currently available.")
        else:
            for book in available_books:
                print("-", book)

    elif choice == "2":
        search_book = input("Enter the book name to search: ")
        found = False

        for book in available_books:
            if book.lower() == search_book.lower():
                print("Book found. It is available for issue.")
                found = True

        for book in issued_books:
            if book.lower() == search_book.lower():
                print("Book found, but it has already been issued.")
                found = True

        if found == False:
            print("Book not found in the library.")

    elif choice == "3":
        issue_book = input("Enter the book name you want to issue: ")
        found = False

        for book in available_books:
            if book.lower() == issue_book.lower():
                issued_books.append(book)
                available_books.remove(book)
                print("Book issued successfully:", book)
                found = True
                break

        if found == False:
            for book in issued_books:
                if book.lower() == issue_book.lower():
                    print("This book has already been issued.")
                    found = True
                    break

        if found == False:
            print("This book is not available in the library.")

    elif choice == "4":
        return_book = input("Enter the book name you want to return: ")
        found = False

        for book in issued_books:
            if book.lower() == return_book.lower():
                available_books.append(book)
                issued_books.remove(book)
                print("Book returned successfully:", book)
                found = True
                break

        if found == False:
            print("This book was not issued by the library.")

    elif choice == "5":
        print("\n--- Issued Books ---")

        if len(issued_books) == 0:
            print("There are no issued books.")
        else:
            for book in issued_books:
                print("-", book)

    elif choice == "6":
        print("Thank you for using the Library Management System!")
        break