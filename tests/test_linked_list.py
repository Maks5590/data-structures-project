from src.linked_list import Node, LinkedList


def test_node_creation():
    node = Node('data1')
    assert node.data == 'data1'
    assert node.next_node is None


def test_linked_list_init():
    ll = LinkedList()
    assert ll.head is None
    assert ll.tail is None


def test_insert_beginning():
    ll = LinkedList()
    ll.insert_beginning('data1')
    ll.insert_beginning('data2')
    assert ll.head.data == 'data2'
    assert ll.head.next_node.data == 'data1'
    assert ll.tail.data == 'data1'


def test_insert_at_end():
    ll = LinkedList()
    ll.insert_at_end('data1')
    ll.insert_at_end('data2')
    ll.insert_at_end('data3')
    assert ll.head.data == 'data1'
    assert ll.tail.data == 'data3'
    assert ll.tail.next_node is None


def test_str():
    ll = LinkedList()
    assert str(ll) == ' -> None'
    ll.insert_at_end('data1')
    ll.insert_at_end('data2')
    assert str(ll) == 'data1 -> data2 -> None'


def test_to_list():
    ll = LinkedList()
    ll.insert_at_end({'id': 1, 'name': 'Alice'})
    ll.insert_at_end({'id': 2, 'name': 'Bob'})
    result = ll.to_list()
    assert result == [{'id': 1, 'name': 'Alice'}, {'id': 2, 'name': 'Bob'}]


def test_to_list_empty():
    ll = LinkedList()
    assert ll.to_list() == []


def test_get_data_by_id():
    ll = LinkedList()
    ll.insert_at_end({'id': 1, 'name': 'Alice'})
    ll.insert_at_end({'id': 2, 'name': 'Bob'})
    result = ll.get_data_by_id(2)
    assert result == {'id': 2, 'name': 'Bob'}


def test_get_data_by_id_not_found():
    ll = LinkedList()
    ll.insert_at_end({'id': 1, 'name': 'Alice'})
    result = ll.get_data_by_id(999)
    assert result is None


def test_get_data_by_id_type_error(capsys):
    ll = LinkedList()
    ll.insert_at_end('not a dict')
    ll.insert_at_end({'id': 1, 'name': 'Alice'})
    result = ll.get_data_by_id(1)
    captured = capsys.readouterr()
    assert 'Данные не являются словарём' in captured.out
    assert result == {'id': 1, 'name': 'Alice'}
