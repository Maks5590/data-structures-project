class Node:
    """Class for queue node."""

    def __init__(self, data, next_node=None):
        """Constructor."""
        self.data = data
        self.next_node = next_node


class Queue:
    """Class for queue."""

    def __init__(self):
        """Constructor."""
        self.head = None
        self.tail = None

    def enqueue(self, data):
        """Add element to queue."""
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            self.tail = new_node

    def dequeue(self):
        """Remove element from queue. Returns None if empty."""
        if self.head is None:
            return None
        data = self.head.data
        self.head = self.head.next_node
        if self.head is None:
            self.tail = None
        return data

    def __str__(self):
        """String representation."""
        result = []
        node = self.head
        while node is not None:
            result.append(str(node.data))
            node = node.next_node
        return '\n'.join(result)
