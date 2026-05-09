from random import randint

number = randint(1,100)

while True:
    guess = int(input('Введите число '))

    if guess < number:
        print('Ваше число меньше загаданного!')
    elif guess > number:
        print('Ваше число больше загаданного!')
    else:
        print('Точно! вы угадали!')
        break

print('молодец! возьми с полки пирожок!')