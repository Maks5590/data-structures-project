import unittest
from src.stack import Node, Stack


class TestNode(unittest.TestCase):
    def test_node_creation(self):
        n1 = Node(5, None)
        assert n1.data == 5
        assert n1.next_node is None

    def test_node_with_next(self):
        n1 = Node(5, None)
        n2 = Node('a', n1)
        assert n2.data == 'a'
        assert n2.next_node == n1


class TestStack(unittest.TestCase):
    def test_stack_init(self):
        stack = Stack()
        assert stack.top is None

    def test_stack_push(self):
        stack = Stack()
        stack.push('data1')
        assert stack.top.data == 'data1'
        assert stack.top.next_node is None

    def test_stack_push_multiple(self):
        stack = Stack()
        stack.push('data1')
        stack.push('data2')
        stack.push('data3')
        assert stack.top.data == 'data3'
        assert stack.top.next_node.data == 'data2'
        assert stack.top.next_node.next_node.data == 'data1'
        assert stack.top.next_node.next_node.next_node is None

    def test_stack_pop(self):
        stack = Stack()
        stack.push('data1')
        stack.push('data2')
        data = stack.pop()
        assert data == 'data2'
        assert stack.top.data == 'data1'

    def test_stack_pop_empty(self):
        stack = Stack()
        data = stack.pop()
        assert data is None


if __name__ == '__main__':
    unittest.main()
