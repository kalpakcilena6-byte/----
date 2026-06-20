import random

secret_num = random.randint(1, 20)

def get_user_input():
    while True:  # Бесконечный цикл для корректного ввода
        try:
            num = int(input('Попробуйте отгадать число от 1 до 20: '))
            if 1 <= num <= 20:
                return num  # Возвращаем число, если оно в диапазоне
            else:
                print('Необходимо ввести число в диапазоне от 1 до 20. Попробуйте еще раз.')
        except ValueError:
            print('Ошибка! Необходимо ввести число. Попробуйте ещё раз.')

def check_guess(secret_num):
    attempts = 5
    i = 1
    
    while i <= attempts:
        user_num = get_user_input()  
        difference = abs(user_num - secret_num)
        
        if difference == 0:
            print('Молодец, ты отгадал число! 🎉')
            return True 
        elif difference == 1:
            print('Горячо! 🔥')
        elif difference <= 5:
            print('Тепло! ☀️')
        else:
            print('Холодно... ❄️')
        
        i += 1
        if i > attempts:
            print(f'Твои попытки закончились! Загаданное число - {secret_num}')
            return False 

def main_g():
    check_guess(secret_num)

main_g()
            