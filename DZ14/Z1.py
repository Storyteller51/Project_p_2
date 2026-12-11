import csv
import re

EMAIL_RE = re.compile(r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$')
PHONE_RE = re.compile(r'^\+375(29|33|44|25)\d{7}$')


def validate(row):
    errors = []
    email = row.get('email', '').strip()
    phone = row.get('phone', '').strip()

    if not EMAIL_RE.match(email):
        errors.append(f'Не то мыло: {email!r}')
    if not PHONE_RE.match(phone):
        errors.append(f'Не тот телефон: {phone!r}')
    return errors

def main(filename='s.csv'):
    f = open(filename, encoding='utf-8', newline='')
    reader = csv.DictReader(f)
    inc = []
    for i, row in enumerate(reader, start=2):
        errs = validate(row)
        if errs:
            inc.append((i, errs))
    f.close()

    if not inc:
        print('Все данные корректны.')
        return

    print('Пользователи с корявыми данными:\n')
    for  name, errs in inc:
        print(f'Пользователь:{name}')
        for e in errs:
            print(f'    - {e}')

main()