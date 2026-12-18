class Node:
    def __init__(self, data, next_node=None):
        self.data = data
        self.next_node = next_node


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_beginning(self, data):
        new_node = Node(data, self.head)
        if self.head is None:
            self.tail = new_node
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            self.tail = new_node

    def __str__(self):
        result = []
        node = self.head
        while node is not None:
            result.append(str(node.data))
            node = node.next_node
        return ' -> '.join(result) + ' -> None'

    def to_list(self):
        """Return a list with all data from the linked list."""
        result = []
        node = self.head
        while node is not None:
            result.append(node.data)
            node = node.next_node
        return result

    def get_data_by_id(self, search_id):
        """Return the first dict with 'id' key matching search_id."""
        node = self.head
        while node is not None:
            try:
                if node.data['id'] == search_id:
                    return node.data
            except TypeError:
                print('Данные не являются словарём')
            node = node.next_node
        return None
