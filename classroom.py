# Завдання 1
# Створіть список із 5 чисел. Виведіть суму всіх елементів.

num = [1,2,3,4,5]
print(sum(num))

# Завдання 2
# Користувач вводить 5 чисел. Збережіть їх у список та виведіть найбільше число.

numbers = []
for i in range(5):
    num_user = int(input('Enter a number: '))
    numbers.append(num_user)
    largest = max(numbers)
    print(largest)

# Завдання 3
# Є список ["apple", "banana", "cherry"].
# Додайте до нього "orange" і видаліть "banana".

fruits = ['apple', 'banana', 'cherry']
fruits.append('orange')
fruits.remove('banana')
print(fruits)

# Завдання 4
# Є список чисел. Виведіть тільки ті числа, які діляться на 2.

numbers = [1,2,8,4,5]
for i in range(5):
    if numbers[i] % 2 == 0:
        print(numbers[i])

# Завдання 5
# Є кортеж (10, 20, 30, 40).
# Виведіть перший і останній елемент.

numbers = (10, 20, 30, 40)
print(numbers[0])
print(numbers[-1])

# Завдання 6
# Є два множини: {1,2,3,4} і {3,4,5,6}.
# Знайдіть їх об’єднання, перетин і різницю.

num1 = {1,2,3,4}
num2 = {3,4,5,6}
a = num1 | num2
print(a)
b = num1 & num2
print(b)
c = num1 - num2
print(c)

# Завдання 7
# Користувач вводить рядок.
# Зробіть з нього множину символів (щоб лишилися тільки унікальні символи).

text = input('Enter a text: ')
a = set(text)
print(a)

# Завдання 8
# Є словник {"name":"Ivan","age":20,"group":"251EC"}.
# Виведіть усі ключі і значення в циклі.

user = {"name":"Ivan","age":20,"group":"251EC"}
for key in user:
    print(key, user[key])

# Завдання 9
# Створіть словник оцінок студентів: {"Ivan":90, "Petro":75, "Olga":100}.
# Знайдіть середню оцінку.

user = {"Ivan":90, "Petro":75, "Olga":100}
a = sum(user.values()) / len(user.values())
print(a)

# Завдання 10
# Користувач вводить слова через пробіл.
# Збережіть їх у список і підрахуйте, скільки разів зустрічається кожне слово.

text = input('Enter a text: ')
words = text.split()
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1
print("Кількість слів:")
for word, count in counts.items():
    print(word, ":", count)