import random

secret_number = random.randint(1, 20)
i = 1

while i <= 5:
    try:
        a = int(input('Попробуйте отгадать число от 1 до 20: ')) 
        
        if a > 20 or a < 1:
            print('Необходимо ввести число в диапазоне от 1 до 20. Попробуйте еще раз.')
            continue 
        
        # Считаем расстояние между числами с помощью abs()
        difference = abs(a - secret_number)
        
        if difference == 0:
            print('Молодец, ты отгадал число! 🎉')
            break
        elif difference == 1:
            print('Горячо! 🔥')
            i += 1
        elif difference <= 5:
            print('Тепло! ☀️')
            i += 1
        else:
            print('Холодно... ❄️')
            i += 1
            
        if i > 5:
            print(f'Твои попытки закончились! Загаданное число - {secret_number}')
            break
            
    except ValueError:
       print('Ошибка! Необходимо ввести число. Попробуйте ещё раз.')
    