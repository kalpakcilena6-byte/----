def get_numbers_greater_than_ten(numbers):
    return [i for i in numbers if i > 10]

while True:
    try:
        count = int(input('Введите количество элементов списка: '))
        if count<=0:
            print('Количество элементов в списке не может быть меньше единицы.')
        else:
            break
    except ValueError:
       print('Ошибка! Необходимо ввести число. Попробуйте ещё раз.')
    
list1 = []
while len(list1) < count:
    try:
        numb = int(input(f'Введите число #{len(list1) + 1}: '))
        list1.append(numb)
    except ValueError:
        print('Ошибка! Введите именно число.')

list2 = get_numbers_greater_than_ten(list1)
if list2:
    print(f'Числа больше десяти: {list2}')
else:
    print('Таких чисел нет.')
