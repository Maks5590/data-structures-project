import pytest

from src.stack import Node, Stack


def test_node_creation():
    node = Node('data1')
    assert node.data == 'data1'
    assert node.next_node is None


def test_stack_init():
    assert Stack().top is None


def test_push():
    stack = Stack()
    stack.push('data1')
    stack.push('data2')
    assert stack.top.data == 'data2'
    assert stack.top.next_node.data == 'data1'


def test_pop():
    stack = Stack()
    stack.push('data1')
    stack.push('data2')
    assert stack.pop() == 'data2'
    assert stack.top.data == 'data1'


def test_pop_empty():
    with pytest.raises(Exception):
        Stack().pop()


def test_str():
    stack = Stack()
    assert str(stack) == ''
    stack.push('data1')
    stack.push('data2')
    assert str(stack) == 'data2\ndata1'
