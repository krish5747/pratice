books = []
command = input("Enter ADD, REMOVE, or SEARCH: ")
if command == "ADD":
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    book = {"title": title, "author": author}
    books.append(book)

    print("Book added successfully")

elif command == "SEARCH":
    title = input("Enter book title to search: ")
    found = False

    for book in books:
        if book["title"].lower() == title.lower():
            print("Book found:", book["title"], "by", book["author"])
            found = True

    if found == False:
        print("Book not found")

elif command == "REMOVE":
    title = input("Enter book title to remove: ")
    found = False

    for book in books:
        if book["title"].lower() == title.lower():
            books.remove(book)
            print("Book removed successfully")
            found = True
            break

    if found == False:
        print("Book not found")

else:
    print("Invalid command")
