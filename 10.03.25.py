"""
open - создает файл с именем
read (для r) - читаешь данные с файла
write (для w и a+) - записать данные в файл
close - закрывает файл
"""
def func():
    doc = open('file.txt', 'w', encoding='utf-8')
    doc.write('hello world!')
    doc.close()

def func2():
    import re
    doc = open('file.txt', 'r', encoding='utf-8')
    result = doc.read()
    arr = re.findall(r"[a-zA-Z]+ [a-zA-Z]+", result)
    print(arr)
    doc.close()
func2()
def func3():
    import re
    doc = open('file.txt', 'r', encoding='utf-8')
    result = doc.read()
    arr = re.findall(r"[a-zA-Z]+ [a-zA-Z]+", result)
    print(arr)
    doc.close()
    gg = arr.index('Lactarius torminosus')
    ar =arr[0:4]
    ff = arr[4:6]
    dd = arr[6:9]

    d = {'Съедобные' : ar,
         'Условно-съедобные' : ff,
         "Ядовитые" : dd}
    print(gg)
    print(ar)
    print(ff)
    print(dd)
    print(d)

func3()

'''
1. Почитать о модуле re и познакомиться с командами: match, findall, finditer
2. Почитать о файлах (File python)
3. Существует список номеров телефонов в файле. Нужно:
   - Написать программу, которая достает номера телефонов
   - Дописать программу так, чтобы номера телефонов были рассортированы по операторам (наппример, 068, 067, 097 - это Киевстар)
   - Дописать программу, так, чтобы результат работы выводился в виде: {"Киевстар": ['068-000-0000'], "Lifecell" ["099-000-0000"] ...}
'''

