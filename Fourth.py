class SmartList(list):
    def remove_duplicates(self):
        return list(set(self))
    
    def get_sum(self):
        return sum(self)


my_list = SmartList([1, 3, 2, 2, 4])

print("Исходный список:", my_list)

my_list.append(5)
print("Добавили '5':", my_list)

my_list.pop()
print("Удалили последний элемент списка:", my_list)

print("Длина списка:", len(my_list))
print("Первый элемент:", my_list[0])

my_list.sort()
print("После сортировки:", my_list)


print("Без дубликатов:", my_list.remove_duplicates())
print("Сумма элементов:", my_list.get_sum())