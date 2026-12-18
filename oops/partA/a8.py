class MemberNotFoundException(Exception):
    def __init__(self,member):
        super().__init__(f"The member {member.name} with {member.member_id} cannot be found")

class BookNotFoundException(Exception):
    def __init__(self,book):        
        super().__init__(f"The book {book.title} cannot be issued")

class BookNotAvailableException(Exception):
    def __init__(self,book):        
        super().__init__(f"The book {book.title} is not available")

class LimitExceeded(Exception):
    def __init__(self):
        super().__init__(f"The limit of issuing book exceeded for the member")

class OtherException(Exception):
    def __init__(self, message):
        super().__init__(f"{message}")


class Book:

    def __init__(self,book_id,title,author,available_flag=True):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available_flag = available_flag

    def set_available_flag(self):
        self.available_flag = not self.available_flag

    def __eq__(self,book_id):
        return self.book_id == book_id

    def __repr__(self):
        return f"{self.book_id} {self.title} {self.author} {self.available_flag}"

class Member:
    def __init__(self, member_id, name, borrowed_list=None, limit=3):
        borrowed_list = []
        self.member_id = member_id
        self.name = name
        self.borrowed_list = borrowed_list
        self.limit = limit
        
    def can_issue(self):
        return True if len(self.borrowed_list) >= 0 and len(self.borrowed_list) < self.limit else False                   

    def can_return(self):
        return True if len(self.borrowed_list) > 0 else False

    def __repr__(self):
        return f"{self.member_id} {self.name} {self.borrowed_list} {self.limit}"

class PremiumMember(Member):
    def __init__(self, member_id, name, borrowed_list=None,limit=5):
        super().__init__(member_id,name,borrowed_list,limit)

class Library:
    members = []
    books = []

    def __init__(self):
        pass

    @staticmethod
    def find_member(member_id):
        member = None
        for that_member in Library.members:
            if that_member.member_id == member_id:
                member = that_member
                return member

        if not member:
            raise MemberNotFoundException(member)
        
    @staticmethod
    def find_book(book_id):
        book = None
        for each_book in Library.books:
            if each_book.book_id == book_id:
                    book = each_book
                    return book        
        if not book:
            raise BookNotFoundException(book)

    @staticmethod
    def add_book(book):        
        Library.books.append(book)

    @staticmethod
    def register_member(member):
        Library.members.append(member)

    @staticmethod
    def issue( book_id, member_id):
        member, book = None, None
        # we will find that whether that member with the member_id exist or not
        member = Library.find_member(member_id)
        # if member EXISTS: 
        if member:
            # We then check whether the member can issue or not
            if member.can_issue():
            # if it can issue -> then we'll check if the book exists
                book = Library.find_book(book_id)
                # if it exists and it is available then we will finally issue the book
                if book.available_flag:
                    member.borrowed_list.append(book)
                    book.set_available_flag()  
                    print(f"The book {book.title} is issued to {member.name}")
                # else not available raise that is is not available
                else: 
                    raise BookNotAvailableException(book)                              

    @staticmethod  
    def return_book(book_id, member_id):
        member, book = None, None
        # we will find that whether that member with the member_id exist or not
        member = Library.find_member(member_id)
        # if member EXISTS: 
        if member:
            # We then check whether the member can return or not
            if member.can_return():
            # if it can return -> then we'll check if the book exists
                book = Library.find_book(book_id)
                # if it exists and it is available then we will finally issue the book
                if book.available_flag:
                    member.borrowed_list.remove(book_id)
                    book.set_available_flag()  
                    print(f"The book {book.title} is returned by {member.name}")
                # else not available raise that is is not available
                else: 
                    raise OtherException("Book cannot be returned in this case")                              

                                
    @staticmethod
    def report():
        print("*****Books******")
        
        for each_book in Library.books:
            print(f"{each_book.title} - {each_book.available_flag}")
        
        for each_member in Library.members:
            print(f"{each_member.name} : {each_member.borrowed_list}")

if __name__ == "__main__":
    # created books
    b1 = Book(2, "Python 101", "Monty Python")
    b2 = Book(4, "Flask 202", "Coral Flask")

    # created members
    m1 = Member(1, "Yash" )
    pm1 = PremiumMember(3, "Suyash" )

    # added books
    Library.add_book(b1)
    Library.add_book(b2)

    # registered members
    Library.register_member(m1)
    Library.register_member(pm1)

    try:
        Library.issue(2,1)
        Library.issue(4,3)
        Library.issue(2,3)
    except(BookNotFoundException, BookNotAvailableException, LimitExceeded) as bnfe:
        print(bnfe)
    
    Library.report()
    
