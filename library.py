def borrow_book(bookname):
    books = open("books.txt", "r")
    booklist = []
    for line in books:
        #print(line.split('|')[1].lower())
        #print(line.split('|')[0].lower())
        #print(line.split('|')[1].strip("\n").lower() == 'y')
        if(line.split('|')[1].strip("\n").lower() == 'y'):
            booklist.append(line.split('|')[0].lower())

    books.seek(0)
    bookname = bookname.lower()
    #print(booklist)
    if bookname in booklist:
        filecontent = ''
        for line in books:
            if (line.split('|')[0].lower() == bookname):
                filecontent += line.split('|')[0] + "|N\n"
            else:
                filecontent += line
        books.close()
        file = open("books.txt", "w")
        file.write(filecontent)
        print(f"{bookname} is Borrowed.\n")
        file.close()

    else:
        print("Book Does Not Found\n")
        

def return_book(bookname):
    books = open("books.txt", "r")
    booklist = []
    for line in books:
        #print(line.split('|')[1].lower())
        #print(line.split('|')[0].lower())
        #print(line.split('|')[1].strip("\n").lower() == 'y')
        if(line.split('|')[1].strip("\n").lower() == 'n'):
            booklist.append(line.split('|')[0].lower())
    
    books.seek(0)
    bookname = bookname.lower()
    #print(booklist)
    if bookname in booklist:
        filecontent = ''
        for line in books:
            if (line.split('|')[0].lower() == bookname):
                filecontent += line.split('|')[0] + "|Y\n"
            else:
                filecontent += line
        books.close()
        file = open("books.txt", "w")
        file.write(filecontent)
        print(f"{bookname} is Returned.\n")
        file.close()

    else:
        print("Book Does Not Found\n")


#borrow_book("C++ Programming")
#return_book("C++ Programming")
