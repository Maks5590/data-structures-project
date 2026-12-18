"""Здесь надо написать тесты с использованием unittest для модуля linked_list."""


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
