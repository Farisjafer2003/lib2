def book_available(bookdetail):
    book_detail = bookdetail.split('|')
    #print(book_detail)
    if(book_detail[1].strip('\n') == 'Y'):
        return "Available"
    else:
        return "Not Available"

def get_all_books():
    books = open("books.txt", "r")
    for book in books:
        bookname = book.split('|')
        availability = book_available(book)
        print(bookname[0] + " --> " + availability)
    books.close()

def get_available_books():
    books = open("books.txt", "r")   
    for book in books:
        bookname = book.split('|')
        availability = book_available(book)
        if(availability == "Available"):
            print(bookname[0])
    books.close()

def bookexists(bookname):
    file = open("books.txt", "r")
    booklist = []
    bookavailability = []
    for line in file:
        booklist.append(line.split('|')[0].lower())
        bookavailability.append(line.split('|')[0] + ":" + line.split('|')[1].strip("\n"))
    file.close()
    #print(booklist)
    bookname = bookname.lower()


    idx=[]
    
    for i in range(len(booklist)):
        book = booklist[i]
        if bookname in book:
            idx.append(i)
        #idx = booklist.index(bookname)
    if(len(idx)):
        for i in idx:
            availability = bookavailability[i].split(':')[1]
            book = bookavailability[i].split(':')[0].lower()
            DisplayBook = bookavailability[i].split(':')[0].capitalize()
            
            if ((bookname in book) and (availability.lower() == 'y')):
                print(f"{DisplayBook} book is present")
            else:
                print(f"{DisplayBook} book is out of stock")
            
    else:
        print("Book not present in library")


#bookexists("c")
#bookexists("Java Programming")
#book_available("C programming|N")
