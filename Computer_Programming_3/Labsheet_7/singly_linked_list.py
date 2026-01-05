class Node:
    def __init__(self, val):
        # Each node holds a value and a pointer to the next node
        self.val = val
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        # Initially, the list has no elements
        self.head = None
        self.tail = None
        self._size = 0  # To track length efficiently

    def insert_start(self, val):
        """Insert a new node at the beginning of the list."""
        new_node = Node(val)

        # Point new node's next to current head
        new_node.next = self.head

        # Update the head to the new node
        self.head = new_node

        # If the list was empty, tail also points to this new node
        if self.tail is None:
            self.tail = new_node

        self._size += 1

    def insert_end(self, val):
        """Insert a new node at the end of the list."""
        new_node = Node(val)

        if not self.head:
            # Empty list → head and tail both become new node
            self.head = self.tail = new_node
        else:
            # Attach the new node after tail and update tail pointer
            self.tail.next = new_node
            self.tail = new_node

        self._size += 1

    def insert_sorted(self, val):
        """
        Insert a new node maintaining ascending order.
        Assumes the list is sorted or empty.
        """
        new_node = Node(val)

        # If list is empty, this becomes both head and tail
        if not self.head:
            self.head = self.tail = new_node
            self._size += 1
            return new_node

        # If new value is smaller than head → insert at beginning
        if val <= self.head.val:
            new_node.next = self.head
            self.head = new_node
            self._size += 1
            return new_node

        # Otherwise, traverse until we find the correct insertion spot
        current = self.head
        while current.next and current.next.val < val:
            current = current.next

        # Insert new node in the correct spot
        new_node.next = current.next
        current.next = new_node

        # If inserted at the end, update the tail
        if new_node.next is None:
            self.tail = new_node

        self._size += 1
        return new_node

    def remove_start(self):
        """Remove the first node and return its value."""
        if not self.head:
            # List is empty
            return None

        removed_val = self.head.val
        self.head = self.head.next
        self._size -= 1

        # If list became empty, tail should also be None
        if self.head is None:
            self.tail = None

        return removed_val

    def remove_end(self):
        """Remove the last node and return its value."""
        if not self.head:
            # List is empty
            return None

        # If only one node
        if self.head == self.tail:
            removed_val = self.head.val
            self.head = self.tail = None
            self._size -= 1
            return removed_val

        # Otherwise, traverse to find the second last node
        current = self.head
        while current.next != self.tail:
            current = current.next

        removed_val = self.tail.val
        self.tail = current
        self.tail.next = None
        self._size -= 1
        return removed_val
    def find(self, val):
        """Return the node with the given value, or None if not found."""
        current = self.head
        while current:
            if current.val == val:
                return current
            current = current.next
        return None

    def is_empty(self):
        """Return True if the list is empty."""
        return self.head is None

    def __len__(self):
        """Return number of elements in the list."""
        return self._size

    def display(self):
        """Return a string representation like '1 -> 2 -> 3'."""
        elements = []
        current = self.head
        while current:
            elements.append(str(current.val))
            current = current.next
        return " -> ".join(elements)
