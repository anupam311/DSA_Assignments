# ldst_toolkit.py
# Unit-2 Assignment: Linear Data Structures Toolkit (LDST)
# Author: Anupam Chaudhary (Roll No.: 2501730151)
# Course: Data Structures (ETCCDS202)
# ---------------------------------------------------------


# ===============================================================
# Task 1: Dynamic Array Simulation
# ===============================================================
class DynamicArray:
    """
    Simulates a dynamic array (like Python list) with manual resizing.
    Internal storage uses a plain list, but resizing/shifting logic is custom.
    """

    def __init__(self, initial_capacity=2):
        self._capacity = initial_capacity
        self._size = 0
        self._data = [None] * self._capacity

    def _resize(self, new_capacity):
        """Double the capacity and copy elements."""
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data = new_data
        self._capacity = new_capacity
        print(f"  [Resize] Capacity doubled to {self._capacity}")

    def append(self, x):
        """Append element; resize if full."""
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        self._data[self._size] = x
        self._size += 1

    def pop(self):
        """Remove and return last element."""
        if self._size == 0:
            print("  [Underflow] Array is empty.")
            return None
        val = self._data[self._size - 1]
        self._data[self._size - 1] = None
        self._size -= 1
        return val

    def print_array(self):
        elements = [self._data[i] for i in range(self._size)]
        print(f"  Array: {elements}  (size={self._size}, capacity={self._capacity})")

    def __len__(self):
        return self._size


# ===============================================================
# Task 2A: Singly Linked List
# ===============================================================
class SLLNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, x):
        node = SLLNode(x)
        node.next = self.head
        self.head = node

    def insert_at_end(self, x):
        node = SLLNode(x)
        if self.head is None:
            self.head = node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = node

    def delete_by_value(self, x):
        if self.head is None:
            print(f"  [Not Found] List is empty. Cannot delete {x}.")
            return
        if self.head.data == x:
            self.head = self.head.next
            return
        curr = self.head
        while curr.next:
            if curr.next.data == x:
                curr.next = curr.next.next
                return
            curr = curr.next
        print(f"  [Not Found] Value {x} not in list.")

    def traverse(self):
        elements = []
        curr = self.head
        while curr:
            elements.append(curr.data)
            curr = curr.next
        print(f"  SLL: {' -> '.join(map(str, elements)) if elements else 'Empty'}")


# ===============================================================
# Task 2B: Doubly Linked List
# ===============================================================
class DLLNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_at_end(self, x):
        node = DLLNode(x)
        if self.head is None:
            self.head = self.tail = node
            return
        node.prev = self.tail
        self.tail.next = node
        self.tail = node

    def insert_after_node(self, target, x):
        """Insert x after first occurrence of target."""
        curr = self.head
        while curr:
            if curr.data == target:
                node = DLLNode(x)
                node.next = curr.next
                node.prev = curr
                if curr.next:
                    curr.next.prev = node
                else:
                    self.tail = node
                curr.next = node
                return
            curr = curr.next
        print(f"  [Not Found] Target {target} not in list.")

    def delete_at_position(self, pos):
        """Delete node at given 0-based position."""
        if self.head is None:
            print("  [Underflow] List is empty.")
            return
        curr = self.head
        idx = 0
        while curr:
            if idx == pos:
                if curr.prev:
                    curr.prev.next = curr.next
                else:
                    self.head = curr.next
                if curr.next:
                    curr.next.prev = curr.prev
                else:
                    self.tail = curr.prev
                return
            curr = curr.next
            idx += 1
        print(f"  [Out of Range] Position {pos} does not exist.")

    def traverse(self):
        elements = []
        curr = self.head
        while curr:
            elements.append(curr.data)
            curr = curr.next
        print(f"  DLL: {' <-> '.join(map(str, elements)) if elements else 'Empty'}")


# ===============================================================
# Task 3A: Stack ADT using SinglyLinkedList
# ===============================================================
class Stack:
    """LIFO Stack using Singly Linked List. Push/pop at head for O(1)."""

    def __init__(self):
        self._sll = SinglyLinkedList()
        self._size = 0

    def push(self, x):
        self._sll.insert_at_beginning(x)
        self._size += 1

    def pop(self):
        if self.is_empty():
            print("  [Underflow] Stack is empty.")
            return None
        val = self._sll.head.data
        self._sll.head = self._sll.head.next
        self._size -= 1
        return val

    def peek(self):
        if self.is_empty():
            print("  [Underflow] Stack is empty.")
            return None
        return self._sll.head.data

    def is_empty(self):
        return self._size == 0

    def size(self):
        return self._size


# ===============================================================
# Task 3B: Queue ADT using SinglyLinkedList
# ===============================================================
class Queue:
    """FIFO Queue using Singly Linked List with head and tail pointers for O(1)."""

    def __init__(self):
        self._head = None
        self._tail = None
        self._size = 0

    def enqueue(self, x):
        node = SLLNode(x)
        if self._tail is None:
            self._head = self._tail = node
        else:
            self._tail.next = node
            self._tail = node
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            print("  [Underflow] Queue is empty.")
            return None
        val = self._head.data
        self._head = self._head.next
        if self._head is None:
            self._tail = None
        self._size -= 1
        return val

    def front(self):
        if self.is_empty():
            print("  [Underflow] Queue is empty.")
            return None
        return self._head.data

    def is_empty(self):
        return self._size == 0

    def size(self):
        return self._size


# ===============================================================
# Task 4: Balanced Parentheses Checker (uses Stack ADT above)
# ===============================================================
def is_balanced(expr):
    """
    Returns True if expr has balanced brackets: (), {}, [].
    Uses the custom Stack implementation (not Python list).
    """
    stack = Stack()
    matching = {')': '(', '}': '{', ']': '['}
    for ch in expr:
        if ch in '({[':
            stack.push(ch)
        elif ch in ')}]':
            if stack.is_empty() or stack.peek() != matching[ch]:
                return False
            stack.pop()
    return stack.is_empty()


# ===============================================================
# Main Runner – All Required Test Cases
# ===============================================================
if __name__ == "__main__":

    # ----------------------------------------------------------
    print("=" * 55)
    print("Task 1: Dynamic Array Simulation")
    print("=" * 55)

    da = DynamicArray(initial_capacity=2)
    print("Appending 10 elements (initial capacity = 2):")
    for i in range(1, 11):
        da.append(i * 10)
        da.print_array()

    print("\nPerforming 3 pops:")
    for _ in range(3):
        val = da.pop()
        print(f"  Popped: {val}")
        da.print_array()

    # ----------------------------------------------------------
    print("\n" + "=" * 55)
    print("Task 2A: Singly Linked List")
    print("=" * 55)

    sll = SinglyLinkedList()
    print("Insert 10 at beginning:")
    sll.insert_at_beginning(10)
    sll.traverse()

    print("Insert 20 at beginning:")
    sll.insert_at_beginning(20)
    sll.traverse()

    print("Insert 30 at beginning:")
    sll.insert_at_beginning(30)
    sll.traverse()

    print("Insert 40 at end:")
    sll.insert_at_end(40)
    sll.traverse()

    print("Insert 50 at end:")
    sll.insert_at_end(50)
    sll.traverse()

    print("Insert 60 at end:")
    sll.insert_at_end(60)
    sll.traverse()

    print("Delete value 20:")
    sll.delete_by_value(20)
    sll.traverse()

    print("Delete value 60 (last node):")
    sll.delete_by_value(60)
    sll.traverse()

    print("Delete value 99 (not in list):")
    sll.delete_by_value(99)
    sll.traverse()

    # ----------------------------------------------------------
    print("\n" + "=" * 55)
    print("Task 2B: Doubly Linked List")
    print("=" * 55)

    dll = DoublyLinkedList()
    for val in [10, 20, 30, 40, 50]:
        dll.insert_at_end(val)
    print("Initial DLL:")
    dll.traverse()

    print("Insert 25 after node with value 20:")
    dll.insert_after_node(20, 25)
    dll.traverse()

    print("Insert 99 after node with value 50 (tail):")
    dll.insert_after_node(50, 99)
    dll.traverse()

    print("Delete at position 1 (0-based):")
    dll.delete_at_position(1)
    dll.traverse()

    print("Delete at position 5 (last node):")
    dll.delete_at_position(5)
    dll.traverse()

    print("Delete at position 0 (head):")
    dll.delete_at_position(0)
    dll.traverse()

    # ----------------------------------------------------------
    print("\n" + "=" * 55)
    print("Task 3A: Stack ADT using Singly Linked List")
    print("=" * 55)

    st = Stack()
    print("Push 100, 200, 300:")
    st.push(100); st.push(200); st.push(300)
    print(f"  Stack size: {st.size()}")
    print(f"  Peek (top): {st.peek()}")
    print(f"  Pop: {st.pop()}")
    print(f"  Pop: {st.pop()}")
    print(f"  Stack size after 2 pops: {st.size()}")
    print(f"  Is empty? {st.is_empty()}")
    print(f"  Pop last: {st.pop()}")
    print(f"  Is empty now? {st.is_empty()}")
    print("  Pop from empty stack:")
    st.pop()

    # ----------------------------------------------------------
    print("\n" + "=" * 55)
    print("Task 3B: Queue ADT using Singly Linked List")
    print("=" * 55)

    q = Queue()
    print("Enqueue A, B, C, D:")
    for ch in ['A', 'B', 'C', 'D']:
        q.enqueue(ch)
    print(f"  Queue size: {q.size()}")
    print(f"  Front: {q.front()}")
    print(f"  Dequeue: {q.dequeue()}")
    print(f"  Dequeue: {q.dequeue()}")
    print(f"  Front after 2 dequeues: {q.front()}")
    print(f"  Queue size: {q.size()}")
    print(f"  Is empty? {q.is_empty()}")
    q.dequeue(); q.dequeue()
    print("  Dequeue from empty queue:")
    q.dequeue()

    # ----------------------------------------------------------
    print("\n" + "=" * 55)
    print("Task 4: Balanced Parentheses Checker")
    print("=" * 55)

    test_cases = [
        ("([])",    True),
        ("([)]",    False),
        ("(((", False),
        ("",        True),
        ("{[()]}",  True),
        ("((()))",  True),
        ("{[(])}",  False),
        (")",       False),
    ]
    for expr, expected in test_cases:
        result = is_balanced(expr)
        display = f'"{expr}"' if expr else '"" (empty)'
        status = "OK" if result == expected else "FAIL"
        print(f"  is_balanced({display:12}) = {str(result):5}  [{status}]")
