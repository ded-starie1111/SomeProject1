#impor t math
#a= float(input('Ведите число a:'))
#print(a)

#b= float(input('Ведите число b:'))
#print(b)
#c = math.sqrt(a**2 + b**2)
#print("Гипотенуза треугольника = ", c)
#print(round(c))

'''
import math 
def number(f):
    if f <= 0: 
        return False
    while f % 2 == 0:  
        f //= 2  
    return f == 1  
print(number(16))  
print(number(18))  
print(number(1))   
'''

"""
import math

def formyla(n):
    return n % 2 == 0
print(formyla(4))
"""
''''''
#import math

#def kolo(r):
#if r > 0:
#  return math.tau * r
#else:
#return False

#print(kolo(5))
#print(kolo(-3))
''''''
#def вероятность_попадания(дистанция):
#from random import randint
#шанс_попадания = randint(1, 100)

#if дистанция < 10 or дистанция > 80:
#  return "Невозможно попасть"

#print(f"Вероятность попадания без дистанции: {шанс_попадания}")
#вероятность = шанс_попадания - дистанция

#if вероятность < 0:
#    вероятность = 0

# return f"Вероятность попадания: {вероятность}%"
#

#print(вероятность_попадания(80))
#print(вероятность_попадания(70))  
#print(вероятность_попадания(60))  
#print(вероятность_попадания(10)) 
#print(вероятность_попадания(5))
#import os
#os.replace('nedoma.py','ggg/nedoma.py')
#print(os.listdir())
#shutil.rmtree('ggg')
#print(os.getcwd()
'''
def gg(f="ghost"):
    return f"Привет,{f}!"
print(gg())
print(gg("Анна"))
'''
'''
import re

def func():
    with open('file.txt', 'r', encoding='utf-8') as doc:
        result = doc.read()
        doc.close()
    pattern = r"\+?\d{1,3}[-.\s]?\d{2,3}[-.\s]?\d{2,3}[-.\s]?\d{2}[-.\s]?\d{2}"
    numbers = re.findall(pattern, result)
    categories = {
        'Kyivstar': [],
        'Vodafone Ukraine': [],
        'lifecell': [],
        '3Mob': [],
        'Интертелеком': []
    }
    if numbers:
        for number in numbers:
            clean_number = re.sub(r"[-.\s]", "", number)
            if clean_number.startswith('+38067') or clean_number.startswith('+38098'):
                categories['Kyivstar'].append(number)
            elif clean_number.startswith('+38050') or clean_number.startswith('+38095'):
                categories['Vodafone Ukraine'].append(number)
            elif clean_number.startswith('+38063') or clean_number.startswith('+38093'):
                categories['lifecell'].append(number)
            elif clean_number.startswith('+38091'):
                categories['3Mob'].append(number)
            else:
                categories['Интертелеком'].append(number)
    print(categories)
func()
'
import tkinter as tk
import random
def numbers1():
    print(random.randint(1, 100))
window = tk.Tk() # создание окна
window.geometry('150x300') # задает размер окна
window.resizable(False, False)

button = tk.Button(width=10, # ширина кнопки
                height=2, # высота кнопки
                bg='red', # цвет фона кнопки
                fg='white', # цвет текста кнопки
                text='Кнопка', # Текст кнопки
                command=numbers1 )# Тригерим кнопку на вызов функции

button.pack(anchor='center') # прикрепляем кнопку
window.mainloop()
'''
'''
import random
human = random.randint(1, 6)
computer = random.randint(1, 6)
if human == computer:
    print("draw")
elif human > computer:
    print("victory")
elif human < computer:
    print("dead")
print(human, computer)
'''
'''
import random
human = random.randint(1, 6)
computer = random.randint(1, 6)

if human > computer:
    print("Победа!")
elif human < computer:
    print("Поражение")
else:
    print("Ничья!")
print(f"human: {human}, computer: {computer}")
'''

'''
import random
import tkinter as tk
def random_color():
    return "#{:06x}".format(random.randint(0, 0xFFFFFF))
def on_button_click():
    button.config(bg=random_color(), fg=random_color())
    texts = ['рр', 'пп!', 'еее!', 'уке!', 'Суке']
    button.config(text=random.choice(texts))
    titles = ['уке!', 'укпе!', 'авп!', 'у4кен!', 'укн!']
    window.title(random.choice(titles))
    window.config(bg=random_color())
window = tk.Tk()
window.geometry('300x400')
window.resizable(False, False)
window.title("Моё приложение")
button = tk.Button(window,
                   width=15,
                   height=2,
                   bg='blue',
                   fg='white',
                   text='Кнопка',
                   command=on_button_click)
button.pack(padx=20, pady=50, anchor='center')

window.mainloop()
'''
'''''''''
import tkinter as tk
from tkinter import messagebox
import time

# --- Главное окно ---
window = tk.Tk()
window.title("Простой органайзер")
window.geometry("320x260")

# --- Переменные ---
mode = "stopwatch"  # "stopwatch" или "timer"
stopwatch_running = False
timer_running = False
start_time = 0
elapsed = 0
remaining = 0
#ТУТ ЧТОБЫ ВСЕ С НУЛЯ ШЛО
# --- Отображение времени ---
time_label = tk.Label(window, text="00:00:00", font=("Arial", 30))
time_label.pack(pady=20)
#ЗАДАЕМ КАКОЙ ДОЛЖЕН БЫТЬ ТЕКСТ
# --- Ввод для таймера ---
hour_entry = tk.Entry(window, width=3)
minute_entry = tk.Entry(window, width=3)
second_entry = tk.Entry(window, width=3)

def show_timer_inputs():
    hour_entry.pack(side="left")
    tk.Label(window, text=":").pack(side="left")
    minute_entry.pack(side="left")
    tk.Label(window, text=":").pack(side="left")
    second_entry.pack(side="left")
#ТУТ МЫ МИНУТЫ И ТД КОРОЧЕ ПРЕКРЕПЛЯЕМ
def hide_timer_inputs():
    hour_entry.pack_forget()
    minute_entry.pack_forget()
    second_entry.pack_forget()

def format_seconds(s):
    h = s // 3600
    m = (s % 3600) // 60
    sec = s % 60
    return f"{h:02}:{m:02}:{sec:02}" # TODO
#ФОРМИРУЕМ В СЕКУНДЫ НУ КОРОЧЕ ПОНЯТНО
# --- Секундомер ---
def start_stopwatch():
    global stopwatch_running, start_time
    if not stopwatch_running:
        stopwatch_running = True
        start_time = time.time() - elapsed
        update_stopwatch()
#КОРОЧЕ ВОЗОБНОВИТЬ ОТЧЕТ ПОСЛЕ ПАУЗЫ И КАЙФУЕШЬ
def stop_stopwatch():
    global stopwatch_running, elapsed
    if stopwatch_running:
        stopwatch_running = False
        elapsed = time.time() - start_time
#получить сумму старого и нового времени.


def reset_stopwatch():
    global stopwatch_running, elapsed
    stopwatch_running = False
    elapsed = 0
    time_label.config(text="00:00:00")

def update_stopwatch():
    if stopwatch_running:
        global elapsed
        elapsed = time.time() - start_time
        time_label.config(text=format_seconds(int(elapsed)))
        window.after(1000, update_stopwatch)

# --- Таймер ---
def start_timer():
    global timer_running, remaining
    if not timer_running:
        try:
            h = int(hour_entry.get())
            m = int(minute_entry.get())
            s = int(second_entry.get())
            total = h*3600 + m*60 + s
            if total <= 0:
                messagebox.showerror("Ошибка", "Введите время больше 0")
                return
            remaining = total
            timer_running = True
            update_timer()
        except ValueError:
            messagebox.showerror("Ошибка", "Введите корректное число в часы, минуты и секунды")

def stop_timer():
    global timer_running
    timer_running = False

def reset_timer():
    global timer_running, remaining
    timer_running = False
    remaining = 0
    time_label.config(text="00:00:00")
#тут мы просто задаем с какого оно будет начинаться
def update_timer():
    global remaining, timer_running
    if timer_running and remaining > 0:
        time_label.config(text=format_seconds(remaining))
        remaining -= 1
        window.after(1000, update_timer)
    elif remaining == 0:
        time_label.config(text="00:00:00")
        timer_running = False
        messagebox.showinfo("Таймер", "Время вышло!")
#ТУТ У НАС ПРОВЕРКИ

def switch_to_stopwatch():
    global mode
    mode = "stopwatch"
    hide_timer_inputs()
    reset_timer()
    reset_stopwatch()
#эта штучка чтобы глобально стерать И ОСТАНАВЛИВАТЬ НУ И ЧТОБЫ ВИДНО НЕ БЫЛО ПОЛЕ ВВОДА
def switch_to_timer():
    global mode
    mode = "timer"
    show_timer_inputs()
    reset_stopwatch()
    reset_timer()
#эта штучка чтобы глобально стерать

def open_calculator_window():
    calc_win = tk.Toplevel()
    calc_win.title("Калькулятор НМТ")
    calc_win.geometry("250x150")
#ТУТ ОКРЫВАЕМ ПРОСТО
    tk.Label(calc_win, text="Введите вес (кг):").pack()
    weight_entry = tk.Entry(calc_win)
    weight_entry.pack()
     #ТОЖЕ ПРОСТО
    tk.Label(calc_win, text="Введите рост (см):").pack()
    height_entry = tk.Entry(calc_win)
    height_entry.pack()
#НУ КОРОЧЕ ПАК УМНАЯ ШТУЧКА ПОМОГАЕТ РАБОТАТЬ ВСЕЙ ШТУЧКЕ
    result_label = tk.Label(calc_win, text="")
    result_label.pack(pady=10)

    def calculate_bmi():
        try:
            weight = float(weight_entry.get())
            height = float(height_entry.get()) / 100
            if weight <= 0 or height <= 0:
                messagebox.showerror("Ошибка", "Вес и рост должны быть больше 0")
                return
            bmi = weight / (height ** 2)
            result_label.config(text=f"Ваш НМТ: {bmi:.2f}")
        except ValueError:
            messagebox.showerror("Ошибка", "Введите числа")

    calc_btn = tk.Button(calc_win, text="Рассчитать", command=calculate_bmi)
    calc_btn.pack()

# Кнопки
frame = tk.Frame(window)
frame.pack(pady=10)


start_btn = tk.Button(frame, text="Старт", command=lambda: start_stopwatch() if mode=="stopwatch" else start_timer())
start_btn.pack(side="left", padx=5)

stop_btn = tk.Button(frame, text="Стоп", command=lambda: stop_stopwatch() if mode=="stopwatch" else stop_timer())
stop_btn.pack(side="left", padx=5)

reset_btn = tk.Button(frame, text="Сброс", command=lambda: reset_stopwatch() if mode=="stopwatch" else reset_timer())
reset_btn.pack(side="left", padx=5)

#Кнопки переключения режимов
mode_frame = tk.Frame(window)
mode_frame.pack(pady=10)

sw_btn = tk.Button(mode_frame, text="Секундомер", command=switch_to_stopwatch)
sw_btn.pack(side="left", padx=10)

tm_btn = tk.Button(mode_frame, text="Таймер", command=switch_to_timer)
tm_btn.pack(side="left", padx=10)
calc_btn = tk.Button(window, text="Открыть калькулятор НМТ", command=open_calculator_window)
calc_btn.pack(pady=10)
window.mainloop()
'''
"""
import random
class Weapon:
    def __init__(self, имя, дамаг):
        self.имя = имя
        self.дамаг = дамаг

    def hit(self, attacker, target):
        print(f"{attacker.имя} атакует {target.имя} с помощью {self.имя}")
        бросок = random.randint(1, 100)
        if бросок > attacker.hit_chance:
            print(f"{attacker.имя} промахнулся!")
            return
        if target.agility():
            print(f"{target.имя} уклонился от атаки!")
            return
        target.хп -= self.дамаг
        print(f"{attacker.имя} нанес {self.дамаг} урона {target.имя}! Осталось {target.хп} хп.")

class BluntWeapon(Weapon):
    def hit(self, attacker, target):
        super().hit(attacker, target)
        if random.randint(1, 100) <= 20:
            print(f"{target.имя} был обезоружен!")

class SlashingWeapon(Weapon):
    def hit(self, attacker, target):
        super().hit(attacker, target)
        if random.randint(1, 100) <= 20:
            print(f"Мощный удар! {attacker.имя} наносит двойной урон!")
            target.хп -= self.дамаг
            print(f"Доп. урон: {self.дамаг}. У {target.имя} осталось {target.хп} хп.")

class CuttingWeapon(Weapon):
    def hit(self, attacker, target):
        super().hit(attacker, target)
        if random.randint(1, 100) <= 20:
            print(f"{attacker.имя} совершает дополнительную атаку!")
            super().hit(attacker, target)

class PiercingWeapon(Weapon):
    def hit(self, attacker, target):
        super().hit(attacker, target)
        if random.randint(1, 100) <= 20:
            attacker.уворот += 10
            print(f"{attacker.имя} увеличивает уклонение на 10%! Текущее: {attacker.уворот}%")


class Герой:
    def __init__(self, имя, скилл, дамаг, уворот, hit_chance):
        self.имя = имя
        self.скилл = скилл
        self.дамаг = int(дамаг)
        self.хп = 200
        self.уворот = int(уворот)
        self.hit_chance = int(hit_chance)
        self.weapon = None

    def информация(self):
        print(f'Имя героя: {self.имя}')
        print(f'Скилл: {self.скилл}')
        print(f'Дамаг: {self.дамаг}')
        print(f'ХП: {self.хп}')
        print(f'Уворот: {self.уворот}%')
        print(f'Шанс попасть: {self.hit_chance}%')
        if self.weapon:
            print(f'Оружие: {self.weapon.имя} (дамаг: {self.weapon.дамаг})')

    def hit(self, враг):
        if self.weapon:
            self.weapon.hit(self, враг)
        else:
            print(f"{self.имя} пытается ударить {враг.имя} без оружия!")
            бросок_атаки = random.randint(1, 100)
            if бросок_атаки > self.hit_chance:
                print(f"{self.имя} промахнулся!")
                return
            if враг.agility():
                print(f"{враг.имя} уклонился от атаки!")
                return
            враг.хп -= self.дамаг
            print(f"{self.имя} нанес {self.дамаг} урона {враг.имя}! Осталось {враг.хп} хп.")

    def is_alive(self):
        if self.хп > 0:
            print(f'{self.имя} жив!')
            return True
        else:
            print(f'{self.имя} повержен!')
            return False

    def agility(self):
        бросок_уворота = random.randint(1, 100)
        return бросок_уворота <= self.уворот
print("1. Дубина (дробящее)")
print("2. Топор (рубящее)")
print("3. Катана (режущее)")
print("4. Копьё (колющее)")

оружие_варианты = [
    BluntWeapon("Дубина", 30),
    SlashingWeapon("Топор", 40),
    CuttingWeapon("Катана", 35),
    PiercingWeapon("Копьё", 25)
]
пудж = Герой("Пудж", "Мясной крюк", 100, 20, 75)
акс = Герой("Акс", "Топор", 120, 15, 60)

пудж.weapon = оружие_варианты[int(input("Выберите оружие для Пуджа (1-4): ")) - 1]
акс.weapon = оружие_варианты[int(input("Выберите оружие для Акса (1-4): ")) - 1]
while пудж.хп > 0 and акс.хп > 0:
    пудж.hit(акс)
    акс.hit(пудж)
    пудж.is_alive()
    акс.is_alive()

print("\nИтог:")
пудж.информация()
акс.информация()
"""
class IDCard:
    def __init__(self, имя, фамилия, пароль, дата_рождения, инн, is_admin=False):
        self.имя = имя
        self.фамилия = фамилия
        self.__пароль = пароль
        self.__дата_рождения = дата_рождения
        self.__инн = инн
        self.is_admin = is_admin

    def show_info(self):
        print(f"Имя: {self.имя}")
        print(f"Фамилия: {self.фамилия}")
        print("Пароль: [Скрыт]")

    def _show_hidden_info(self):
        if not self.is_admin:
            return False
        print("Скрытая информация:")
        self.__show_pwd()
        self.__show_tax()
        self.__show_birth_date()
        return True

    def __show_pwd(self):
        print(f"Пароль: {self.__пароль}")

    def __show_tax(self):
        print(f"ИНН: {self.__инн}")

    def __show_birth_date(self):
        print(f"Дата рождения: {self.__дата_рождения}")



пользователь = IDCard("Кирилл", "Слободенюк", "qwerty123", "27.07.2009", "1234567890", is_admin=False)
админ = IDCard("Админ", "Системы", "adminpass", "01.01.1990", "9876543210", is_admin=True)
print("Пользователь:")
пользователь.show_info()
if not пользователь._show_hidden_info():
    print("Нет доступа к скрытой информации.\n")
print("Админ:")
админ.show_info()
админ._show_hidden_info()

