import pytest

from src.stack import Node, Stack


def test_node_creation():
    node = Node('data1')
    assert node.data == 'data1'
    assert node.next_node is None


def test_node_with_next():
    node1 = Node('data1')
    node2 = Node('data2', node1)
    assert node2.data == 'data2'
    assert node2.next_node == node1


def test_stack_init():
    stack = Stack()
    assert stack.top is None


def test_push():
    stack = Stack()
    stack.push('data1')
    assert stack.top.data == 'data1'
    assert stack.top.next_node is None

    stack.push('data2')
    assert stack.top.data == 'data2'
    assert stack.top.next_node.data == 'data1'


def test_pop():
    stack = Stack()
    stack.push('data1')
    data = stack.pop()
    assert data == 'data1'
    assert stack.top is None


def test_pop_multiple():
    stack = Stack()
    stack.push('data1')
    stack.push('data2')
    data = stack.pop()
    assert data == 'data2'
    assert stack.top.data == 'data1'

    data = stack.pop()
    assert data == 'data1'
    assert stack.top is None


def test_pop_empty_stack():
    stack = Stack()
    with pytest.raises(Exception):
        stack.pop()
