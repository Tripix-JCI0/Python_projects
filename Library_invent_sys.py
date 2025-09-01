import json
import os 

FIle_path = 'library.json'

def load_data():
    if not os.path.exists(FIle_path):
        return[]
    
    with open(FIle_path,'r') as file:
        return json.load(file)
    
def save_data(data):
    sort= sorted(data,key = lambda x:x["id"])
    with open(FIle_path,'w')as file:
        json.dump(sort,file,indent=4)


def add_book(data):
    while True:
        title = input("Enter book title: ")
        author = input("Enter author name: ")
        year = input("Enter published year: ")

        if not year.isdigit():
            print("\nInvalid year enter a numeric.")
            continue
        
        year = int(year)
        book_id = (len(data)+1)
        book = {
            "id" : book_id,
            "title" : title,
            "author" : author,
            "year" : year,
            "available" : True
        }
        data.append(book)
        save_data(data)
        print(f"\nBook '{title}' added successfully!")
        break

def view_books(data):
    available_books = [book for book in data if book["available"]]

    if not available_books:
        print("\nNo Books available!")
        return

    authors = {
        data["author"] for data in available_books
    }       
    sort = sorted(data,key=lambda x:x["title"])
    for i in sort:
        print(f"ID : {i['id']},Title : {i['title']},Author : {i['author']},Year : {i['year']} ")
    print("\nUnique Authors in Library:", authors)

def borrow_book(data):
    while True:
    
        book_id = input("\nEnter book ID to borrow / 0 to see the list of book : ")
        
        if book_id == "0":
            view_books(data)
            continue

        if not book_id.isdigit():
            print("\nEnter a numric ID!")
            continue
        if not any(book["available"] for book in data):
                print("\nNo Books available!")
                break
        
        book_id = int(book_id)
        
        for book in data:
            
            if book["id"] == book_id:
                if book["available"]:
                    book["available"] = False
                    save_data(data)
                    print(f"\nYou borrowed '{book['title']}'.")
                    return
                else:
                    print("\nBook is already borrowed.")
                    return
        print("\nBook ID not found.")

def return_book(data):
    while True:
        book_id = input("\nEnter the book ID to return / 0 to see the list of book : ")

        if book_id == "0":
            view_books(data)
            continue

        if not book_id.isdigit():
            print("\nEnter a numric ID!")
            continue

        book_id = int(book_id)

        for book in data:
            if book["id"] == book_id:
                if not book["available"]:
                    book["available"] = True
                    save_data(data)
                    print(f"You returned '{book['title']}'.")
                    return
                else:
                    print("This book was not borrowed.")
                    return
        print("Book ID not found.")
        continue
def delete_book(data):
    while True:
        book_id = input("\nEnter the book ID to delete / 0 to see the list of book : ")

        if book_id == "0":
            view_books(data)
            continue


        if not book_id.isdigit():
            print("\nEnter a numric ID!")
            continue

        book_id = int(book_id)

        for book in data:
            if book["id"] == book_id:
                data.remove(book)
                save_data(data)
                print(f"\nBook '{book['title']}' deleted successfully!")
                return
        print("Book ID not found.")
        continue


def main():
    data = load_data()

    while True:
        print("""\nLibrary Book Inventory System
        1. Add New Book
        2. View Available Books
        3. Borrow Book
        4. Return Book
        5. Delete Book
        6. Exit""")

        choice = input("Enter your choice: ")

        if not choice.isdigit():
            print("\nPlease input numeric number")
            continue
            
        choice = int(choice)

        if choice == 1:
            add_book(data)
        elif choice == 2:
            view_books(data)
        elif choice == 3:
            borrow_book(data)
        elif choice == 4:
            return_book(data)
        elif choice == 5:
            delete_book(data)
        elif choice == 6:
            print("Exiting... Goodbye!")
            break
        else:
            print("\nInvalid choice. Try again(1,2,3,4,5,6).")

if __name__ =="__main__":
    main()