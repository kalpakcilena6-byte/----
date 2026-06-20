def get_average_grade(students):
    total_grade = 0
    # Перебираем словари напрямую, без range(0, 5)
    for student in students:
        total_grade += student["grade"]
        
    # Делим на реальную длину списка, сколько бы студентов там ни было
    return total_grade / len(students)

def get_adult_students(students):
    adult_list = []
    for student in students:
        if student["age"] >= 18:
            adult_list.append(student["name"])
    return adult_list
    

def main():
    students = [
        {"name": "Аня", "age": 19, "grade": 4.8},
        {"name": "Дима", "age": 17, "grade": 3.9},
        {"name": "Лена", "age": 20, "grade": 4.9},
        {"name": "Максим", "age": 18, "grade": 4.2},
        {"name": "Оля", "age": 17, "grade": 4.5}
    ]
    
    # Функции теперь "чистые" (только считают), а выводим результат мы в main()
    avg = get_average_grade(students)
    adults = get_adult_students(students)
    
    print(f"Средний балл группы: {avg:.2f}") # :.2f округлит до 2 знаков после запятой
    print(f"Совершеннолетние студенты: {', '.join(adults)}")
   
main()