"""
Contact Search System Using Data Structures
Author: Hakim Athamnia

A small contact manager that combines:
- a doubly linked list  -> keeps every contact, can be read forward and backward
- a hash table (dict)   -> finds a contact by its exact name in O(1) on average
- a naive substring search -> finds every name that contains a keyword
"""


# ---------- 1. Contact ----------
class Contact:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def __str__(self):
        return f"{self.name} - {self.phone}"


# ---------- 2. Doubly linked list ----------
class Node:
    """One element of the list: a contact and two pointers."""

    def __init__(self, contact):
        self.contact = contact
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None  # first node
        self.tail = None  # last node
        self.size = 0

    def append(self, contact):
        """Adds a contact at the end of the list in O(1), thanks to the tail pointer."""
        new_node = Node(contact)
        if self.head is None:  # empty list
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def forward(self):
        """Returns the contacts from the first to the last (follows next)."""
        contacts = []
        current = self.head
        while current is not None:
            contacts.append(current.contact)
            current = current.next
        return contacts

    def backward(self):
        """Returns the contacts from the last to the first (follows prev)."""
        contacts = []
        current = self.tail
        while current is not None:
            contacts.append(current.contact)
            current = current.prev
        return contacts


# ---------- 4. Naive substring search ----------
def naive_search(text, pattern):
    """
    Returns True if pattern appears in text.
    Naive algorithm: try every starting position of text and compare
    the characters one by one. Complexity: O(n * m).
    The comparison ignores upper and lower case.
    """
    text = text.lower()
    pattern = pattern.lower()
    n = len(text)
    m = len(pattern)

    if m == 0:
        return False

    for start in range(n - m + 1):
        j = 0
        while j < m and text[start + j] == pattern[j]:
            j += 1
        if j == m:  # all the characters of the pattern matched
            return True
    return False


# ---------- 3. Contact book (list + hash table) ----------
class ContactBook:
    def __init__(self):
        self.contacts_list = DoublyLinkedList()  # order of insertion
        self.contacts_by_name = {}               # hash table: name -> Contact

    @staticmethod
    def _key(name):
        # The key ignores case and extra spaces: "alice" and " Alice " are the same contact
        return name.strip().lower()

    def add_contact(self, name, phone):
        """
        Adds a contact to the linked list AND to the hash table.
        Both structures store the same Contact object (same reference).
        Returns the contact, or None if the name already exists.
        """
        key = self._key(name)
        if key in self.contacts_by_name:
            return None

        contact = Contact(name.strip(), phone.strip())
        self.contacts_list.append(contact)
        self.contacts_by_name[key] = contact
        return contact

    def search_by_name(self, name):
        """Exact search with the hash table: O(1) on average."""
        return self.contacts_by_name.get(self._key(name))

    def search_by_keyword(self, keyword):
        """Substring search: goes through the list and tests each name."""
        return [contact for contact in self.contacts_list.forward()
                if naive_search(contact.name, keyword)]

    def all_forward(self):
        return self.contacts_list.forward()

    def all_backward(self):
        return self.contacts_list.backward()


# ---------- 5. Text menu ----------
MENU = """
1. Add Contact
2. Search by Keyword
3. Search by Exact Name
4. View All (Forward)
5. View All (Backward)
6. Exit
"""


def print_contacts(contacts):
    if not contacts:
        print("No contacts yet.")
    for contact in contacts:
        print(contact)


def main():
    book = ContactBook()

    while True:
        print(MENU)
        option = input("Enter option: ").strip()

        if option == "1":
            name = input("Name: ").strip()
            phone = input("Phone: ").strip()
            if not name or not phone:
                print("Name and phone cannot be empty.")
            elif not phone.lstrip("+").isdigit():
                print("The phone number must contain only digits.")
            elif book.add_contact(name, phone) is None:
                print(f"A contact named '{name}' already exists.")
            else:
                print("Contact added.")

        elif option == "2":
            keyword = input("Search keyword: ").strip()
            matches = book.search_by_keyword(keyword)
            if matches:
                for contact in matches:
                    print(f"Match found: {contact}")
            else:
                print("No match found.")

        elif option == "3":
            name = input("Name: ").strip()
            contact = book.search_by_name(name)
            if contact:
                print(f"Contact found: {contact}")
            else:
                print("Contact not found.")

        elif option == "4":
            print_contacts(book.all_forward())

        elif option == "5":
            print_contacts(book.all_backward())

        elif option == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option, please choose a number between 1 and 6.")


if __name__ == "__main__":
    main()
