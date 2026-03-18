class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list

    def __iter__(self):
        self.main_list_index = 0  # индекс текущего подсписка
        self.nested_list_index = 0  # индекс текущего элемента в подсписке
        return self

    def __next__(self):
        # Проверяем, не вышли ли мы за пределы основного списка
        if self.main_list_index >= len(self.list_of_list):
            raise StopIteration

        # Получаем текущий подсписок
        current_list = self.list_of_list[self.main_list_index]

        # Проверяем, не вышли ли мы за пределы текущего подсписка
        if self.nested_list_index >= len(current_list):
            # Переходим к следующему подсписку и сбрасываем индекс элемента
            self.main_list_index += 1
            self.nested_list_index = 0
            # Рекурсивно вызываем __next__ для нового подсписка
            return self.__next__()

        # Получаем текущий элемент
        item = current_list[self.nested_list_index]

        # Увеличиваем индекс элемента для следующего вызова
        self.nested_list_index += 1

        return item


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


if __name__ == '__main__':
    test_1()
    print("Функция test отработала")