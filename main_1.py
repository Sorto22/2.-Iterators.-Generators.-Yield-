class FlatIterator:
    def __init__(self, list_of_list):
        self.list_of_list = list_of_list

    def __iter__(self):
        self.index = 0
        self.index_name = 0
        return self

    def __next__(self):
        while self.index < len(self.list_of_list):
            if self.index_name < len(self.list_of_list[self.index]):
                item = self.list_of_list[self.index][self.index_name]
                self.index_name += 1
                return item

            self.index += 1
            self.index_name = 0

        raise StopIteration


def test_1():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    print('test_1 passed')


if __name__ == '__main__':
    test_1()
