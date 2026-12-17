class Node:
    """Класс для узла стека"""

    def __init__(self, data, next_node=None):
        """Конструктор класса Node."""
        self.data = data
        self.next_node = next_node


class Stack:
    """Класс для стека"""

    def __init__(self):
        """Конструктор класса Stack"""
        self.top = None

    def push(self, data):
        """Метод для добавления элемента на вершину стека."""
        self.top = Node(data, self.top)

    def pop(self):
        """Метод для удаления элемента с вершины стека."""
        if self.top is None:
            raise Exception('Stack is empty')
        data = self.top.data
        self.top = self.top.next_node
        return data

    def __str__(self):
        """Магический метод для строкового представления объекта."""
        result = []
        node = self.top
        while node is not None:
            result.append(str(node.data))
            node = node.next_node
        return '\n'.join(result)
