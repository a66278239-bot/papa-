def calculator():
    while True:
        print("\nВведите 'q' для выхода.")
        a_input = input("Первое число: ")
        if a_input.lower() == "q":
            break

        op = input("Операция (+, -, *, /, **, %): ")
        if op.lower() == "q":
            break

        b_input = input("Второе число: ")
        if b_input.lower() == "q":
            break

        try:
            a = float(a_input)
            b = float(b_input)

            if op == "+":
                result = a + b
            elif op == "-":
                result = a - b
            elif op == "*":
                result = a * b
            elif op == "/":
                if b == 0:
                    print("Ошибка: деление на ноль.")
                    continue
                result = a / b
            elif op == "**":
                result = a**b
            elif op == "%":
                if b == 0:
                    print("Ошибка: деление на ноль.")
                    continue
                result = a % b
            else:
                print("Неизвестная операция.")
                continue

            print(f"Результат: {result}")
        except ValueError:
            print("Ошибка: введите корректные числа.")


if __name__ == "__main__":
    calculator()
