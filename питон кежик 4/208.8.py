def get_weekday_name(day_num):
    weekdays = [
        'Понедельник', 'Вторник', 'Среда', 
        'Четверг', 'Пятница', 'Суббота', 'Воскресенье'
    ]
    
    if 1 <= day_num <= 7:
        return weekdays[day_num - 1]
    else:
        return 'Ошибка: введите число от 1 до 7'

print(get_weekday_name(1))
print(get_weekday_name(5))
print(get_weekday_name(9))