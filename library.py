books=[]
issuedbook=[]
def add_book():
    name=input("Enter the name of the book:")
    books.append(name)
    print(f"{name} is added to the library")
def show_book():
    if(books==[]):
        print("No books available")
    else:
        for i in books:
            print(i)
def borrow_book():
    n=input("Enter the book you want to borrow")
    if(n in books):
        issuedbook.append(n)
        books.remove(n)
        print(f"{n} is issued")
    else:
        print(f"{n} is not available")
def return_book():
    n=input("Enter the book name u want to return")
    if(n in issuedbook):
        issuedbook.remove(n)
        books.append(n)
        print(f"{n} is returned")
    else:
        print("No such book was issued")

def library():
    while True:
        print("menu")
        print("1-Add book")
        print("2-Show book")
        print("3-Borrow book")
        print("4-Return book")
        print("5-Exit")
        n=int(input("Enter your choice:"))
        if(n==1):
            add_book()
        elif(n==2):
            show_book()
        elif(n==3):
            borrow_book()
        elif(n==4):
            return_book()
        elif(n==5):
            print("Thank you! Visit again😊")
            break
        else:
            print("Invalid choice")

    
library()

