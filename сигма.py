import random

# Список фруктов и их редкость
fruits = [
    "Bomb (Обычный)",
    "Spin (Обычный)",
    "Flame (Необычный)",
    "Ice (Необычный)",
    "Buddha (Легендарный)",
    "Kitsune (Мифический)",
    "дракон (гейский)",
    "тигр (гейский)"

]
choices = [35,35,10,10,4,2,1,3]


beli = 500000  # Твой баланс
spin_cost = 100000  # Цена одной прокрутки

print("Добро пожаловать в Blox Fruits Gacha!")

while True:
    print("\nТвой баланс:", beli, "Бели")
    choice = input("Нажми Enter чтобы крутить фрукт (или напиши 'exit' для выхода): ")

    if choice == "exit":
        print("Пока! Удачи в прокачке.")
        break

    if beli >= spin_cost:
        beli = beli - spin_cost
        dropped_fruit = random.choices(fruits, weights=choices, k=1)[0]

        print("Тебе выпал фрукт:", dropped_fruit)
    else:
        print("Не хватает Бели! Иди фармить квесты.")
        break
