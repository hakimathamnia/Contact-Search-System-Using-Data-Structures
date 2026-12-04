"""
Tests of the contact search system.
Run with: python -m unittest test_contact_search.py
"""

import unittest

from contact_search import ContactBook, DoublyLinkedList, Contact, naive_search


class TestNaiveSearch(unittest.TestCase):
    def test_match_at_start_middle_end(self):
        self.assertTrue(naive_search("Alice", "Al"))
        self.assertTrue(naive_search("Alice", "lic"))
        self.assertTrue(naive_search("Alice", "ce"))

    def test_ignores_case(self):
        self.assertTrue(naive_search("Alice", "aLI"))

    def test_no_match(self):
        self.assertFalse(naive_search("Alice", "Bob"))
        self.assertFalse(naive_search("Al", "Alice"))  # pattern longer than text
        self.assertFalse(naive_search("Alice", ""))


class TestDoublyLinkedList(unittest.TestCase):
    def test_forward_and_backward(self):
        dll = DoublyLinkedList()
        for name in ["A", "B", "C"]:
            dll.append(Contact(name, "1"))
        self.assertEqual([c.name for c in dll.forward()], ["A", "B", "C"])
        self.assertEqual([c.name for c in dll.backward()], ["C", "B", "A"])
        self.assertEqual(dll.size, 3)

    def test_empty_list(self):
        dll = DoublyLinkedList()
        self.assertEqual(dll.forward(), [])
        self.assertEqual(dll.backward(), [])


class TestContactBook(unittest.TestCase):
    def setUp(self):
        self.book = ContactBook()
        self.book.add_contact("Alice", "1234567890")
        self.book.add_contact("Alan", "5550001111")
        self.book.add_contact("Bob", "0987654321")

    def test_search_by_name(self):
        self.assertEqual(self.book.search_by_name("Bob").phone, "0987654321")
        self.assertEqual(self.book.search_by_name("alice").name, "Alice")  # case ignored
        self.assertIsNone(self.book.search_by_name("Charlie"))

    def test_search_by_keyword(self):
        names = [c.name for c in self.book.search_by_keyword("Al")]
        self.assertEqual(names, ["Alice", "Alan"])
        self.assertEqual(self.book.search_by_keyword("xyz"), [])

    def test_duplicate_name_refused(self):
        self.assertIsNone(self.book.add_contact("alice", "111"))
        self.assertEqual(len(self.book.all_forward()), 3)

    def test_same_object_in_list_and_hash_table(self):
        from_list = self.book.all_forward()[0]
        from_table = self.book.search_by_name("Alice")
        self.assertIs(from_list, from_table)

    def test_display_order(self):
        self.assertEqual([c.name for c in self.book.all_forward()], ["Alice", "Alan", "Bob"])
        self.assertEqual([c.name for c in self.book.all_backward()], ["Bob", "Alan", "Alice"])


if __name__ == "__main__":
    unittest.main()
