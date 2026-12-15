#импортируем из библиотеки kivy то, что понадобится:
from kivy.app import App # базовый класс приложения
from kivy.uix.button import Button #кнопка
from kivy.uix.boxlayout import BoxLayout #контейнер, раскладывающий виджеты в ряд или столбец
from kivy.uix.textinput import TextInput #ввод текста
from kivy.core.window import Window #окно программы
from kivy.graphics import Color, Line #цвет линий
from kivy.utils import get_color_from_hex #перевод цвета из кода
from kivy.uix.widget import Widget #невидимый виджет
import math #математические функции

class BorderButton(Button):  #кнопка
    def __init__(self, border_color=(0, 0, 0, 1), border_width=1.5, **kwargs):  #цвет рамки и ее толщина
        super().__init__(**kwargs)
        self.background_normal = ''  #убираем стандартную картинку-фон кнопки

        # Настройки шрифта для всех кнопок
        self.bold = True
        self.font_size = 32
        self.font_name = 'Arial'

        with self.canvas.after: #Рисуем рамку на canvas.after — поверх содержимого кнопки
            Color(*border_color) #цвет линии
            self.outline = Line(width=border_width, rectangle=(self.x, self.y, self.width, self.height))

        self.bind(pos=self.update_border, size=self.update_border)

    def update_border(self, *args): #Вписываем прямоугольник рамки внутрь кнопки с небольшим отступом
        w = self.outline.width
        self.outline.rectangle = (self.x + w, self.y + w, self.width - w * 2, self.height - w * 2)

class MainApp(App):
    # ИСПРАВЛЕНО словарь функций вынесен в атрибут класса. Теперь его удобно распишять
    FUNCTIONS = {
        "factorial": math.factorial,
        "sqrt": math.sqrt,
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "ln": math.log,
        "log": math.log10,
        "pi": math.pi,
        "asin": math.asin,
        "acos": math.acos,
        "atan": math.atan,
        "abs": abs,
    }

    # ИСПРАВЛЕНО соответствие кнопок → имён функций.
    # Вместо 11 отдельных elif — один elif ниже.
    FUNC_BUTTONS = {
        "n!": "factorial",
        "sqrt": "sqrt",
        "sin": "sin",
        "cos": "cos",
        "tan": "tan",
        "ln": "ln",
        "log": "log",
        "asin": "asin",
        "acos": "acos",
        "atan": "atan",
        "abs": "abs",

    }

    def build(self):  #строит интерфейс, вызывается при запуске
        Window.clearcolor = (1, 1, 1, 1) #белый фон окна
        main_layout = BoxLayout(orientation="vertical", padding=10, spacing=10)

        #Экран калькулятора (поле ввода)
        self.solution = TextInput(
            multiline=False,
            readonly=False,
            halign="right",
            font_size=55,
            font_name='Arialbd',
            background_normal = '',
            background_active = '',
            background_disabled_normal = '',
            background_color = (1, 0.75, 0.8, 1)
        )
        main_layout.add_widget(self.solution)

        buttons = [
            ["n!", "x³", "x²", "abs", "1/x", "DEL", "C", "7", "8", "9"],
            ["sin", "cos", "tan", "ln", "log", "*", "+", "4", "5", "6"],
            ["sqrt", "asin", "acos", "atan", "π", "/", "-", "1", "2", "3"],
            ["", "", "", "", "%", "^", ".", "(", "0", ")"],
        ]

        for row in buttons:
            h_layout = BoxLayout(spacing=5)
            for label in row:
                if label == "":  # невидимый виджет
                    h_layout.add_widget(Widget())
                    continue
                # ИСПРАВЛЕНО: убран pos_hint — в BoxLayout он не работает
                button = BorderButton(
                    text=label,
                    background_color=get_color_from_hex('#0abab5'),
                    border_color=(0.1, 0.3, 0.3, 1),
                    border_width=1.5
                )
                button.bind(on_press=self.on_button_press)
                h_layout.add_widget(button)
            main_layout.add_widget(h_layout)

        # ИСПРАВЛЕНО (рекомендация 1): убран pos_hint у кнопки «=»
        equals_button = BorderButton(
            text="=",
            background_color=get_color_from_hex('#f075ae'),
            border_color=(0.5, 0.1, 0.3, 1),
            border_width=1.5
        )
        equals_button.bind(on_press=self.on_solution)  # при нажатии — считаем
        main_layout.add_widget(equals_button)

        return main_layout # возвращаем готовый интерфейс

    def on_button_press(self, instance):
        text = instance.text # надпись нажатой кнопки

        if self.solution.text in ["Нельзя делить на ноль", "Ошибка"]:
            self.solution.text = ""

        # ИСПРАВЛЕНО (рекомендация 4): один elif для всех функций вместо 11
        if text == "C":  # полная очистка экрана
            self.solution.text = ""
        elif text == "DEL":  # стереть последний символ
            self.solution.text = self.solution.text[:-1]
        elif text == "1/x":  # обернуть в 1/
            self.solution.text = f"1/({self.solution.text})"
        elif text == "x²":  # дописать «в квадрате»
            self.solution.text += "**2"
        elif text == "x³":  # дописать «в кубе»
            self.solution.text += "**3"
        elif text == "%":  # процент = деление на 100
            self.solution.text += "/100"
        elif text == "π":  # число пи
            self.solution.text += "pi"
        elif text == "^": #ввозведение в степень
            self.solution.text += "**"
        elif text in self.FUNC_BUTTONS:  # любая функция: sin, cos, ln, log, n!, sqrt и т.д.
            self.solution.text = f"{self.FUNC_BUTTONS[text]}({self.solution.text})"
        else:
            # цифры, точка, +, -, *, /, (, ), ^ — дописываем как есть
            self.solution.text += instance.text


    #Нажатие «=»: считаем выражение на экране
    def on_solution(self, instance):
        if self.solution.text:  # если экран не пустой
            try:
                # ИСПРАВЛЕНО : длинная строка разбита на строки,
                # словарь функций берётся из атрибута класса
                self.solution.text = str(eval(
                    self.solution.text,
                    self.FUNCTIONS
                ))
            except ZeroDivisionError:
                self.solution.text = "Нельзя делить на ноль"
            except Exception:
                self.solution.text = "Ошибка"

#запускаем выражение
if __name__ == '__main__':
    MainApp().run()