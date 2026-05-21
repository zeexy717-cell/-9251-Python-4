name = 'Ayur'
surname = 'Kuular'
course = 2

def show_student_info(first_name, last_name, course_number):
    formatted_name = first_name.capitalize()
    formatted_surname = last_name.upper()
    
    print(f"Студент: {formatted_surname} {formatted_name}")
    print(f"Курс: {course_number}")
    show_student_info(name, surname, course)