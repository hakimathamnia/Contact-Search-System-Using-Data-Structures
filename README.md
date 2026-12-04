# Contact Search System Using Data Structures

**Author:** Hakim Athamnia ([@hakimathamnia](https://github.com/hakimathamnia)) · GoMyCode – Data Structures: Basic Data Structures

A simple contact manager in Python, used from a text menu. It combines three ideas of the course:

| Need | Data structure / algorithm | Why |
|---|---|---|
| Keep all the contacts and show them in both directions | **Doubly linked list** | each node has a `prev` and a `next` pointer |
| Find a contact by its exact name quickly | **Hash table** (Python `dict`) | lookup in O(1) on average |
| Find all the names that contain a keyword | **Naive substring search** | simple string matching, written by hand |

## How it is built (`contact_search.py`)

### 1. `Contact`
Stores a `name` and a `phone`.

### 2. `Node` and `DoublyLinkedList`
- `Node` holds a contact and two pointers, `prev` and `next`.
- The list keeps a `head` (first node) and a `tail` (last node), so adding at the end is O(1).
- `forward()` starts at `head` and follows `next`, `backward()` starts at `tail` and follows `prev`.

### 3. `ContactBook`
- Every new contact is stored **in the linked list and in the dict at the same time**, and both point to the **same `Contact` object**. There is no copy, so the two structures always stay consistent.
- The key of the dict is the name in lower case without extra spaces. So searching `alice` finds `Alice`, and two contacts cannot have the same name.

### 4. `naive_search(text, pattern)`
For each starting position in the name, it compares the characters of the keyword one by one. If all of them match, the keyword is found.
- Complexity: O(n × m), with n the length of the name and m the length of the keyword. That is fine for short strings like names.
- The comparison ignores upper and lower case.

### 5. Text menu
`main()` shows the menu and calls the right method. It also checks the input:
- empty name or phone;
- a phone number with something other than digits;
- a name that already exists;
- an invalid menu option.

## Example

```
1. Add Contact
2. Search by Keyword
3. Search by Exact Name
4. View All (Forward)
5. View All (Backward)
6. Exit

Enter option: 1
Name: Alice
Phone: 1234567890
Contact added.

Enter option: 1
Name: Bob
Phone: 0987654321
Contact added.

Enter option: 2
Search keyword: Al
Match found: Alice - 1234567890

Enter option: 3
Name: bob
Contact found: Bob - 0987654321

Enter option: 4
Alice - 1234567890
Bob - 0987654321

Enter option: 5
Bob - 0987654321
Alice - 1234567890

Enter option: 6
Goodbye!
```

## Complexity summary

| Operation | Complexity |
|---|---|
| Add a contact | O(1) on average (end of the list + dict) |
| Search by exact name | O(1) on average (dict) |
| Search by keyword | O(k × n × m) — every name is tested |
| Display forward / backward | O(k) |

(k = number of contacts)

## Run it

Python 3 is required, no external library.

```bash
python contact_search.py
```

## Tests

`test_contact_search.py` checks the naive search, the linked list in both directions, the hash table lookup, duplicate names, and that the list and the dict share the same object.

```bash
python -m unittest test_contact_search.py
```

```
Ran 10 tests in 0.000s

OK
```
