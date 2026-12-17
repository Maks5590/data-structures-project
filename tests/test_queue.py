import pytest

from src.queue import Node, Queue


def test_node_creation():
    node = Node('data1')
    assert node.data == 'data1'
    assert node.next_node is None


def test_queue_init():
    queue = Queue()
    assert queue.head is None
    assert queue.tail is None


def test_enqueue():
    queue = Queue()
    queue.enqueue('data1')
    queue.enqueue('data2')
    queue.enqueue('data3')
    assert queue.head.data == 'data1'
    assert queue.head.next_node.data == 'data2'
    assert queue.tail.data == 'data3'
    assert queue.tail.next_node is None


def test_dequeue():
    queue = Queue()
    queue.enqueue('data1')
    queue.enqueue('data2')
    assert queue.dequeue() == 'data1'
    assert queue.head.data == 'data2'


def test_dequeue_empty():
    with pytest.raises(Exception):
        Queue().dequeue()


def test_str():
    assert str(Queue()) == ''
    queue = Queue()
    queue.enqueue('data1')
    queue.enqueue('data2')
    queue.enqueue('data3')
    assert str(queue) == 'data1\ndata2\ndata3'
