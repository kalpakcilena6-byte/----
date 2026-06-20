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
    

def save_report_to_file(students, filename):
    av_grade = get_average_grade(students)
    adult_stud = get_adult_students(students)
    with open(filename, "w", encoding="utf-8") as file:
        file.write(f'---ОТЧЕТ ПО ГРУППЕ--- \nСредний балл: {av_grade} \nСписок взрослых студентов: {', '.join(adult_stud)}')
    return True


def main():
    students = [
        {"name": "Аня", "age": 19, "grade": 4.8},
        {"name": "Дима", "age": 17, "grade": 3.9},
        {"name": "Лена", "age": 20, "grade": 4.9},
        {"name": "Максим", "age": 18, "grade": 4.2},
        {"name": "Оля", "age": 17, "grade": 4.5}
    ]
    file = 'report.txt'
    save = save_report_to_file(students, file)
    print(save)
main()