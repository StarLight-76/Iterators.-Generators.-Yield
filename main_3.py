class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list

    def __iter__(self):
        # Используем стек для обхода в глубину
        self.stack = [iter(self.list_of_list)]
        return self

    def __next__(self):
        # Пока есть элементы в стеке
        while self.stack:
            try:
                # Пытаемся получить следующий элемент с верхнего итератора в стеке
                item = next(self.stack[-1])
            except StopIteration:
                # Если текущий итератор закончился, удаляем его из стека
                self.stack.pop()
                continue

            # Если элемент - список, добавляем его итератор в стек
            if isinstance(item, list):
                self.stack.append(iter(item))
            else:
                # Если элемент не список, возвращаем его
                return item

        # Если стек пуст, значит все элементы обработаны
        raise StopIteration


def test_3():
    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']


if __name__ == '__main__':
    test_3()
    print("test_3 пройден")