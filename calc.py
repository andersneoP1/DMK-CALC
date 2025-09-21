print("Калькулятор запущен!")
print("Для выхода введите 'выход'")

while True:
    try:
        vvod = input("Введите выражение: ")

        if vvod.lower() == 'выход':
            print("Пока!")
            break

        if '+' in vvod:
            parts = vvod.split('+')
            if len(parts) == 2:
                a = float(parts[0])
                b = float(parts[1])
                result = a + b
                print(f"Ответ: {result}")
            else:
                print("Ошибка: слишком много плюсов")

        elif '-' in vvod:
            parts = vvod.split('-')
            if len(parts) == 2:
                a = float(parts[0])
                b = float(parts[1])
                result = a - b
                print(f"Ответ: {result}")
            else:
                print("Ошибка: слишком много минусов")

        elif '*' in vvod:
            parts = vvod.split('*')
            if len(parts) == 2:
                a = float(parts[0])
                b = float(parts[1])
                result = a * b
                print(f"Ответ: {result}")
            else:
                print("Ошибка: слишком много умножить")

        elif '/' in vvod:
            parts = vvod.split('/')
            if len(parts) == 2:
                a = float(parts[0])
                b = float(parts[1])
                if b == 0:
                    print("Ошибка: на ноль делить нельзя")
                else:
                    result = a / b
                    print(f"Ответ: {result}")
            else:
                print("Ошибка: слишком много делить")

        elif '//' in vvod:
            parts = vvod.split('//')
            if len(parts) == 2:
                a = float(parts[0])
                b = float(parts[1])
                if b == 0:
                    print("Ошибка: на ноль делить нельзя")
                else:
                    result = a // b
                    print(f"Ответ: {result}")
            else:
                print("Ошибка: что-то не так с делением")

        elif '%' in vvod:
            parts = vvod.split('%')
            if len(parts) == 2:
                a = float(parts[0])
                b = float(parts[1])
                if b == 0:
                    print("Ошибка: на ноль делить нельзя")
                else:
                    result = a % b
                    print(f"Ответ: {result}")
            else:
                print("Ошибка: что-то не так с остатком")

        elif '**' in vvod:
            parts = vvod.split('**')
            if len(parts) == 2:
                a = float(parts[0])
                b = float(parts[1])
                result = a ** b
                print(f"Ответ: {result}")
            else:
                print("Ошибка: что-то не так со степенью")

        elif '==' in vvod:
            parts = vvod.split('==')
            if len(parts) == 2:
                a = parts[0].strip()
                b = parts[1].strip()
                try:
                    num_a = float(a)
                    num_b = float(b)
                    result = num_a == num_b
                except:
                    result = a == b
                print(f"Ответ: {result}")
            else:
                print("Ошибка: что-то не так с равно")

        elif '!=' in vvod:
            parts = vvod.split('!=')
            if len(parts) == 2:
                a = parts[0].strip()
                b = parts[1].strip()
                try:
                    num_a = float(a)
                    num_b = float(b)
                    result = num_a != num_b
                except:
                    result = a != b
                print(f"Ответ: {result}")
            else:
                print("Ошибка: что-то не так с не равно")

        elif '>=' in vvod:
            parts = vvod.split('>=')
            if len(parts) == 2:
                a = float(parts[0])
                b = float(parts[1])
                result = a >= b
                print(f"Ответ: {result}")
            else:
                print("Ошибка: что-то не так с больше или равно")

        elif '<=' in vvod:
            parts = vvod.split('<=')
            if len(parts) == 2:
                a = float(parts[0])
                b = float(parts[1])
                result = a <= b
                print(f"Ответ: {result}")
            else:
                print("Ошибка: что-то не так с меньше или равно")

        elif '>' in vvod and '>=' not in vvod and '>>' not in vvod:
            parts = vvod.split('>')
            if len(parts) == 2:
                a = float(parts[0])
                b = float(parts[1])
                result = a > b
                print(f"Ответ: {result}")
            else:
                print("Ошибка: что-то не так с больше")

        elif '<' in vvod and '<=' not in vvod and '<<' not in vvod:
            parts = vvod.split('<')
            if len(parts) == 2:
                a = float(parts[0])
                b = float(parts[1])
                result = a < b
                print(f"Ответ: {result}")
            else:
                print("Ошибка: что-то не так с меньше")

        # Логические операторы
        elif ' and ' in vvod:
            parts = vvod.split(' and ')
            if len(parts) == 2:
                a = parts[0].strip().lower()
                b = parts[1].strip().lower()
                bool_a = a == 'true' or a == '1'
                bool_b = b == 'true' or b == '1'
                result = bool_a and bool_b
                print(f"Ответ: {result}")
            else:
                print("Ошибка: что-то не так с AND")

        elif ' or ' in vvod:
            parts = vvod.split(' or ')
            if len(parts) == 2:
                a = parts[0].strip().lower()
                b = parts[1].strip().lower()
                bool_a = a == 'true' or a == '1'
                bool_b = b == 'true' or b == '1'
                result = bool_a or bool_b
                print(f"Ответ: {result}")
            else:
                print("Ошибка: что-то не так с OR")

        elif vvod.startswith('not '):
            part = vvod[4:].strip()
            bool_val = part.lower() == 'true' or part == '1'
            result = not bool_val
            print(f"Ответ: {result}")

        elif ' & ' in vvod:
            parts = vvod.split(' & ')
            if len(parts) == 2:
                a = int(parts[0])
                b = int(parts[1])
                result = a & b
                print(f"Ответ: {result}")
            else:
                print("Ошибка: что-то не так с побитовым И")

        elif ' | ' in vvod:
            parts = vvod.split(' | ')
            if len(parts) == 2:
                a = int(parts[0])
                b = int(parts[1])
                result = a | b
                print(f"Ответ: {result}")
            else:
                print("Ошибка: что-то не так с побитовым ИЛИ")

        elif ' ^ ' in vvod:
            parts = vvod.split(' ^ ')
            if len(parts) == 2:
                a = int(parts[0])
                b = int(parts[1])
                result = a ^ b
                print(f"Ответ: {result}")
            else:
                print("Ошибка: что-то не так с XOR")

        elif vvod.startswith('~'):
            try:
                num = int(vvod[1:])
                result = ~num
                print(f"Ответ: {result}")
            except:
                print("Ошибка: не число после ~")

        elif ' << ' in vvod:
            parts = vvod.split(' << ')
            if len(parts) == 2:
                a = int(parts[0])
                b = int(parts[1])
                result = a << b
                print(f"Ответ: {result}")
            else:
                print("Ошибка: что-то не так с сдвигом влево")

        elif ' >> ' in vvod:
            parts = vvod.split(' >> ')
            if len(parts) == 2:
                a = int(parts[0])
                b = int(parts[1])
                result = a >> b
                print(f"Ответ: {result}")
            else:
                print("Ошибка: что-то не так с сдвигом вправо")

        elif ' in ' in vvod and 'not in' not in vvod:
            parts = vvod.split(' in ')
            if len(parts) == 2:
                element = parts[0].strip().strip('"').strip("'")
                collection = parts[1].strip()

                if collection.startswith('[') and collection.endswith(']'):
                    items = collection[1:-1].split(',')
                    items = [item.strip().strip('"').strip("'") for item in items]
                    result = element in items
                    print(f"Ответ: {result}")
                elif collection.startswith('"') and collection.endswith('"'):
                    text = collection[1:-1]
                    result = element in text
                    print(f"Ответ: {result}")
                else:
                    print("Ошибка: непонятная коллекция для поиска")
            else:
                print("Ошибка: что-то не так с IN")

        elif 'not in' in vvod:
            parts = vvod.split('not in')
            if len(parts) == 2:
                element = parts[0].strip().strip('"').strip("'")
                collection = parts[1].strip()

                if collection.startswith('[') and collection.endswith(']'):
                    items = collection[1:-1].split(',')
                    items = [item.strip().strip('"').strip("'") for item in items]
                    result = element not in items
                    print(f"Ответ: {result}")
                elif collection.startswith('"') and collection.endswith('"'):
                    text = collection[1:-1]
                    result = element not in text
                    print(f"Ответ: {result}")
                else:
                    print("Ошибка: непонятная коллекция для поиска")
            else:
                print("Ошибка: что-то не так с NOT IN")

        # Операторы тождественности
        elif ' is ' in vvod and 'is not' not in vvod:
            parts = vvod.split(' is ')
            if len(parts) == 2:
                a = parts[0].strip()
                b = parts[1].strip()
                try:
                    num_a = float(a)
                    num_b = float(b)
                    result = num_a is num_b
                except:
                    result = a is b
                print(f"Ответ: {result}")
            else:
                print("Ошибка: что-то не так с IS")

        elif 'is not' in vvod:
            parts = vvod.split('is not')
            if len(parts) == 2:
                a = parts[0].strip()
                b = parts[1].strip()
                try:
                    num_a = float(a)
                    num_b = float(b)
                    result = num_a is not num_b
                except:
                    result = a is not b
                print(f"Ответ: {result}")
            else:
                print("Ошибка: что-то не так с IS NOT")

        else:
            print("Ошибка: не понял что делать")

    except ValueError:
        print("Ошибка: введите нормальные числа")
    except Exception as e:
        print(f"Какая-то ошибка: {e}")