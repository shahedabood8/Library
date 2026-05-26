library = []
wishlist = []

#add individual books to the library
book_name = input("Enter the name of the book you own \n")
library.append(book_name)
#add individual books to the wishlist
book_name = input("Enter the name of the book you want\n")
wishlist.append(book_name)  

print("Your library contains:", library)

#manage the wishlist
book_name = input("Enter the name of the book you want to add from your wishlist\n")
acquired_book = input("Enter the name of the book you acquired\n")
if acquired_book in wishlist:
    library.append(acquired_book)
    wishlist.remove(acquired_book)
   
    print("updated library:", library)
    print("updated wishlist:", wishlist)

    #Dotation books

    donated_book = input("Enter the name of the book you want to donate\n")
    if donated_book in library:
        library.remove(donated_book)
        print("updated library after donation:", library)
