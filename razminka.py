# 2026-11-03 - Разминка

a = str(input("Введите вашу строку, а мы скажем оно палиндром или нет "))
a = a.lower()
result = ""
for i in a:
    if i.isalpha() == False:
        result += ""
    else:
        result += i
if result == result[::-1]:
    print("Да")
else:
    print("Нет")
