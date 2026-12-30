# Лабораторная работа 3
# Работа со строками и цикл while
# Пример: "привет мир" -> Количество слов: 2, Слова в обратном порядке: ['мир', 'привет']

text = input("Введите предложение: ")
words = text.split()

count = 0
i = len(words) - 1
reversed_words = []

while i >= 0:
    reversed_words.append(words[i])
    count = count + 1
    i = i - 1

print("Количество слов:", count)
print("Слова в обратном порядке:", reversed_words)