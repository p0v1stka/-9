import array as arr
import random

my_array = arr.array('i', [random.randint(1, 55) for _ in range(6)])
print(f"Початковий масив: {my_array}")

sorted_list = sorted(list(my_array))
sorted_array = arr.array('i', sorted_list)
print(f"Відсортований масив: {sorted_array}")

first_half = arr.array('i', sorted_array[:3])
second_half = arr.array('i', sorted_array[3:])
print(f"Перші 3 елементи: {first_half}")
print(f"Останні 3 елементи: {second_half}")

smallest_element = sorted_array[0]

my_array.remove(smallest_element)
print(f"Початковий масив після видалення найменшого елемента ({smallest_element}): {my_array}")