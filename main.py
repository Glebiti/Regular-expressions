from pprint import pprint
import re
import csv

# читаем адресную книгу в формате CSV в список contacts_list
with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

print("Исходные данные:")
pprint(contacts_list)
print("\n" + "=" * 50 + "\n")


# TODO 1: выполните пункты 1-3 ДЗ

def format_phone(phone):
    """Приводит телефон к стандартному формату"""
    if not phone:
        return ''

    # Удаляем все нецифровые символы, кроме добавочного номера
    phone = phone.strip()

    # Используем регулярное выражение для извлечения основной части и добавочного номера
    pattern = r'(\d{0,3})?[\s\-\(\)]*(\d{3})[\s\-\(\)]*(\d{3})[\s\-\(\)]*(\d{2})[\s\-\(\)]*(\d{2})(?:\s*\(?доб\.?\s*(\d+)\)?)?'
    match = re.search(pattern, phone)

    if match:
        groups = match.groups()
        main_number = f"+7({groups[1]}){groups[2]}-{groups[3]}-{groups[4]}"

        # Если есть добавочный номер
        if groups[5]:
            return f"{main_number} доб.{groups[5]}"
        else:
            return main_number

    return phone


def process_contacts(contacts):
    """Обрабатывает контакты: форматирует ФИО и телефоны, объединяет дубли"""
    processed = {}

    for contact in contacts[1:]:  # Пропускаем заголовок
        # Обрабатываем ФИО
        lastname, firstname, surname, organization, position, phone, email = contact

        # Объединяем первые три поля и разбиваем по пробелам
        fio_parts = " ".join([lastname, firstname, surname]).split()

        # Заполняем ФИО (может быть 2 или 3 части)
        if len(fio_parts) >= 3:
            lastname, firstname, surname = fio_parts[0], fio_parts[1], fio_parts[2]
        elif len(fio_parts) == 2:
            lastname, firstname, surname = fio_parts[0], fio_parts[1], ''
        else:
            lastname, firstname, surname = fio_parts[0], '', ''

        # Форматируем телефон
        formatted_phone = format_phone(phone)

        # Создаем ключ для группировки (Фамилия + Имя)
        key = (lastname, firstname)

        # Если такой человек уже есть, объединяем данные
        if key in processed:
            existing = processed[key]
            # Объединяем данные, отдавая предпочтение непустым значениям
            existing['surname'] = existing['surname'] or surname
            existing['organization'] = existing['organization'] or organization
            existing['position'] = existing['position'] or position
            existing['phone'] = existing['phone'] or formatted_phone
            existing['email'] = existing['email'] or email
        else:
            # Создаем новую запись
            processed[key] = {
                'lastname': lastname,
                'firstname': firstname,
                'surname': surname,
                'organization': organization,
                'position': position,
                'phone': formatted_phone,
                'email': email
            }

    # Преобразуем обратно в список
    result = [['lastname', 'firstname', 'surname', 'organization', 'position', 'phone', 'email']]

    for contact_data in processed.values():
        result.append([
            contact_data['lastname'],
            contact_data['firstname'],
            contact_data['surname'],
            contact_data['organization'],
            contact_data['position'],
            contact_data['phone'],
            contact_data['email']
        ])

    return result


# Обрабатываем контакты
processed_contacts = process_contacts(contacts_list)

print("Обработанные данные:")
pprint(processed_contacts)

# TODO 2: сохраните получившиеся данные в другой файл
with open("phonebook.csv", "w", encoding="utf-8", newline='') as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(processed_contacts)

print("\nФайл 'phonebook.csv' успешно создан!")