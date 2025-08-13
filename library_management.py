class Library:
    def __init__(self, library_name, location, contact_no):
        self.library_name = library_name
        self.location = location
        self.contact_no = contact_no
        self.books = {}

    def library_details(self):
        print('\n--------Library Details --------')
        print(f'Library Name : {self.library_name}')
        print(f'Location     : {self.location}')
        print(f'Contact No   : {self.contact_no}')
        self.display_books()

    def add_book(self, title, author, count):
        if title in self.books:
            self.books[title]['count'] += count
        else:
            self.books[title] = {'author': author, 'count': count}
        print(f"\n Added '{title}' by {author} (x{count}) to {self.library_name}.")
        self.display_books()

    def display_books(self):
        print(f"\n Available Books in {self.library_name}:")
        print("-" * 55)
        print(f"{'Title':<25} {'Author':<20} {'Count'}")
        print("-" * 55)
        has_books = False
        for title, info in self.books.items():
            if info['count'] > 0:
                print(f"{title:<25} {info['author']:<20} {info['count']}")
                has_books = True
        if not has_books:
            print("No books available.")
        print("-" * 55)


class User:
    def __init__(self, name, contact_no, location):
        self.name = name
        self.contact_no = contact_no
        self.location = location

    def user_details(self):
        print("\n------------------------------- User's Details ---------------------------------")
        print(f'Username   : {self.name}')
        print(f'Contact No : {self.contact_no}')
        print(f'Location   : {self.location}')


class Member(User, Library):
    def __init__(self, library_name, lib_location, lib_contact, member_name, user_contact, user_location):
        User.__init__(self, member_name, user_contact, user_location)
        Library.__init__(self, library_name, lib_location, lib_contact)
        self.issued_books = []

    def issue_book(self, title):
        if title in self.books and self.books[title]['count'] > 0:
            self.books[title]['count'] -= 1
            self.issued_books.append(title)
            print(f"\n {self.name} issued the book: {title}")
        else:
            print(f"\n Book '{title}' is not available for issue.")
        self.display_books()

    def return_book(self, title):
        if title in self.issued_books:
            self.books[title]['count'] += 1
            self.issued_books.remove(title)
            print(f"\n🔁 {self.name} returned the book: {title}")
        else:
            print(f"\n{self.name} does not have the book: {title}")
        self.display_books()


class Staff(User, Library):
    def __init__(self, library_name, lib_location, lib_contact, staff_name, staff_contact, staff_location):
        User.__init__(self, staff_name, staff_contact, staff_location)
        Library.__init__(self, library_name, lib_location, lib_contact)

    def staff_info(self):
        print(f"\n Staff: {self.name} works at {self.library_name}")
        print(f" Location: {self.location} |  Contact: {self.contact_no}")



member1 = Member(
    library_name="New Library",
    lib_location="Kalamboli",
    lib_contact="892232356",
    member_name="Rutuja Mane",
    user_contact="9999999999",
    user_location="Kalamboli"
)

member1.library_details()

member1.add_book("Python Basics", "Guido van Rossum", 2)
member1.add_book("Java for Beginners", "James Gosling", 1)
member1.user_details()

member1.issue_book("Python Basics")
member1.issue_book("Java for Beginners")
member1.return_book("Python Basics")

staff1 = Staff(
    library_name="Central Library",
    lib_location="Navi Mumbai",
    lib_contact="8123456789",
    staff_name="Mr. Sharma",
    staff_contact="9988776655",
    staff_location="Navi Mumbai"
)

staff1.add_book("C++ Primer", "Stanley Lippman", 3)
staff1.staff_info()
