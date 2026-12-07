import kivy
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.widget import Widget
from kivy.uix.scrollview import ScrollView
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.popup import Popup
from kivy.core.window import Window
from kivy.core.clipboard import Clipboard
from kivy.metrics import sp
from kivy.graphics import Color, RoundedRectangle, Ellipse
import json
import os

Window.clearcolor = (1, 1, 1, 1)

# Путь для сохранения данных аккаунта
USER_DATA_FILE = 'user_data.json'

def save_user_data(phone, password, name="", email=""):
    data = {
        "phone": phone,
        "password": password,
        "name": name,
        "email": email
    }
    with open(USER_DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    print("✅ Данные аккаунта сохранены!")

def load_user_data():
    if os.path.exists(USER_DATA_FILE):
        try:
            with open(USER_DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return None
    return None

# ==========================================
# КЛАССЫ ДЛЯ ЭЛЕМЕНТОВ ИНТЕРФЕЙСА
# ==========================================
class RoundedTextInput(BoxLayout):
    def __init__(self, hint_text="", password=False, input_type='text', **kwargs):
        super().__init__(orientation='horizontal', size_hint=(1, None), height=sp(60), padding=sp(2), **kwargs)
        with self.canvas.before:
            Color(0.3, 0.7, 1, 1)
            self.rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[sp(20)])
        self.bind(pos=self.update_rect, size=self.update_rect)
        
        self.text_input = TextInput(
            hint_text=hint_text, multiline=False, font_size=sp(18), password=password,
            input_type=input_type, background_normal='', background_active='', 
            background_color=(1, 1, 1, 1), padding=(sp(15), sp(15)), cursor_color=(0, 0, 0, 1)
        )
        self.add_widget(self.text_input)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size

class FloatingPlusButton(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size_hint = (None, None)
        self.size = (sp(65), sp(65))
        self.pos_hint = {'right': 0.95, 'y': 0.1} # Чуть подняли над нижним меню
        self.text = "+"
        self.font_size = sp(40)
        self.bold = True
        self.background_color = (0, 0, 0, 0)
        self.color = (1, 1, 1, 1)
        with self.canvas.before:
            Color(0.1, 0.5, 1, 1)
            self.circle = Ellipse(pos=self.pos, size=self.size)
        self.bind(pos=self.update_circle, size=self.update_circle)
        
    def update_circle(self, *args):
        self.circle.pos = self.pos
        self.circle.size = self.size

# НИЖНЕЕ МЕНЮ С КНОПКАМИ
class BottomMenu(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='horizontal', size_hint=(1, None), height=sp(70), pos_hint={'x': 0, 'y': 0}, padding=(sp(10), sp(5)), **kwargs)
        
        # Рисуем голубую рамку вокруг меню
        with self.canvas.before:
            Color(0.3, 0.7, 1, 1) # Голубая рамка
            self.rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[sp(20)])
        
        self.bind(pos=self.update_rect, size=self.update_rect)
        
        # Кнопки в меню (пока просто текст)
        btn_chats = Button(text="Чаты", background_color=(0,0,0,0), color=(0.1, 0.5, 1, 1), bold=True, font_size=sp(16))
        btn_account = Button(text="Аккаунт", background_color=(0,0,0,0), color=(0.1, 0.5, 1, 1), bold=True, font_size=sp(16))
        btn_settings = Button(text="Настройки", background_color=(0,0,0,0), color=(0.1, 0.5, 1, 1), bold=True, font_size=sp(16))
        
        self.add_widget(btn_chats)
        self.add_widget(btn_account)
        self.add_widget(btn_settings)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size

# ==========================================
# ЭКРАН РЕГИСТРАЦИИ
# ==========================================
class RegisterScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        main_layout = FloatLayout()
        
        scroll = ScrollView(size_hint=(1, 1))
        self.layout = BoxLayout(orientation='vertical', spacing=sp(15), padding=(sp(20), sp(20), sp(20), sp(20)), size_hint_y=None)
        self.layout.bind(minimum_height=self.layout.setter('height'))
        
        title = Label(text="Telefrom", font_size=sp(32), color=(0.1, 0.5, 1, 1), bold=True, size_hint=(1, None), height=sp(60))
        self.layout.add_widget(title)
        
        self.name_input = RoundedTextInput(hint_text="Ваше имя")
        self.layout.add_widget(self.name_input)
        
        self.email_input = RoundedTextInput(hint_text="Электронная почта")
        self.layout.add_widget(self.email_input)
        
        self.phone_input = RoundedTextInput(hint_text="Номер телефона", input_type='number')
        self.layout.add_widget(self.phone_input)
        
        self.password_input = RoundedTextInput(hint_text="Придумайте пароль", password=True)
        self.layout.add_widget(self.password_input)
        
        reg_btn = Button(text="Зарегистрироваться", font_size=sp(20), bold=True, size_hint=(1, None), height=sp(55), background_color=(0.3, 0.7, 1, 1), color=(1, 1, 1, 1))
        reg_btn.bind(on_press=self.create_account)
        self.layout.add_widget(reg_btn)
        
        scroll.add_widget(self.layout)
        main_layout.add_widget(scroll)
        self.add_widget(main_layout)

    def create_account(self, instance):
        phone = self.phone_input.text_input.text.strip()
        password = self.password_input.text_input.text
        
        if not phone or not password:
            print("❌ Введите телефон и пароль!")
            return
            
        # Сохраняем данные
        save_user_data(
            phone=phone, 
            password=password,
            name=self.name_input.text_input.text,
            email=self.email_input.text_input.text
        )
        
        print("✅ Регистрация пройдена! Переход на экран чатов...")
        self.manager.current = 'chats'

# ==========================================
# ЭКРАН ВХОДА (ЛОГИН)
# ==========================================
class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        main_layout = FloatLayout()
        
        scroll = ScrollView(size_hint=(1, 1))
        self.layout = BoxLayout(orientation='vertical', spacing=sp(15), padding=(sp(20), sp(50), sp(20), sp(20)), size_hint_y=None)
        self.layout.bind(minimum_height=self.layout.setter('height'))
        
        title = Label(text="Вход в Telefrom", font_size=sp(28), color=(0.1, 0.5, 1, 1), bold=True, size_hint=(1, None), height=sp(60))
        self.layout.add_widget(title)
        
        self.phone_input = RoundedTextInput(hint_text="Номер телефона", input_type='number')
        self.layout.add_widget(self.phone_input)
        
        self.password_input = RoundedTextInput(hint_text="Пароль", password=True)
        self.layout.add_widget(self.password_input)
        
        login_btn = Button(text="Войти", font_size=sp(20), bold=True, size_hint=(1, None), height=sp(55), background_color=(0.3, 0.7, 1, 1), color=(1, 1, 1, 1))
        login_btn.bind(on_press=self.login)
        self.layout.add_widget(login_btn)
        
        scroll.add_widget(self.layout)
        main_layout.add_widget(scroll)
        self.add_widget(main_layout)

    def login(self, instance):
        phone = self.phone_input.text_input.text.strip()
        password = self.password_input.text_input.text
        
        saved_data = load_user_data()
        
        if saved_data and saved_data['phone'] == phone and saved_data['password'] == password:
            print("✅ Успешный вход! Переход на экран чатов...")
            self.manager.current = 'chats'
        else:
            print("❌ Неверный номер телефона или пароль!")

# ==========================================
# ГЛАВНЫЙ ЭКРАН С ЧАТАМИ (С НИЖНИМ МЕНЮ)
# ==========================================
class ChatsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        main_layout = FloatLayout()
        
        # Верхняя часть (Заголовок и Поиск)
        top_layout = BoxLayout(orientation='vertical', size_hint=(1, None), height=sp(160), pos_hint={'top': 1})
        
        app_name = Label(text="Telefrom", font_size=sp(24), color=(0.1, 0.5, 1, 1), bold=True, size_hint=(1, None), height=sp(50))
        top_layout.add_widget(app_name)
        top_layout.add_widget(Widget(size_hint=(1, None), height=sp(15)))
        
        search_layout = BoxLayout(size_hint=(1, None), height=sp(60), padding=(sp(20), 0, sp(20), sp(10)))
        self.search_input = RoundedTextInput(hint_text="Поиск по юзернейму...")
        search_layout.add_widget(self.search_input)
        top_layout.add_widget(search_layout)
        
        main_layout.add_widget(top_layout)
        
        # Кнопка плюс
        self.fab = FloatingPlusButton()
        self.fab.bind(on_press=self.on_add_chat)
        main_layout.add_widget(self.fab)
        
        # Нижнее меню
        bottom_menu = BottomMenu()
        main_layout.add_widget(bottom_menu)
        
        self.add_widget(main_layout)

    def on_add_chat(self, instance):
        invite_text = "Привет! Присоединяйся ко мне в новом мессенджере Telefrom! Скачивай по ссылке: https://telefrom.app"
        try:
            Clipboard.copy(invite_text)
            print("Текст скопирован в буфер обмена")
        except Exception as e:
            print(f"Не удалось скопировать: {e}")

        content = BoxLayout(orientation='vertical', spacing=sp(10), padding=sp(10))
        label = Label(text="Ссылка-приглашение скопирована!\n\nВставьте её в любой мессенджер, чтобы пригласить друга.", halign='center', valign='middle', color=(0, 0, 0, 1))
        label.bind(size=label.setter('text_size'))
        btn_close = Button(text="Понятно", size_hint=(1, None), height=sp(50), background_color=(0.3, 0.7, 1, 1), color=(1, 1, 1, 1))
        content.add_widget(label)
        content.add_widget(btn_close)
        
        popup = Popup(title="Пригласить друзей", content=content, size_hint=(0.8, 0.4), background_color=(1, 1, 1, 1), separator_color=(0.3, 0.7, 1, 1))
        btn_close.bind(on_release=popup.dismiss)
        popup.open()

# ==========================================
# ЗАПУСК ПРИЛОЖЕНИЯ
# ==========================================
class TelefromApp(App):
    def build(self):
        self.title = "Telefrom"
        sm = ScreenManager()
        
        sm.add_widget(RegisterScreen(name='register'))
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(ChatsScreen(name='chats'))
        
        # Проверяем, сохранен ли аккаунт
        saved_data = load_user_data()
        if saved_data:
            print("🔍 Найден сохраненный аккаунт. Переход на экран входа.")
            sm.current = 'login'
        else:
            print("🔍 Аккаунт не найден. Переход на экран регистрации.")
            sm.current = 'register'
            
        return sm

if __name__ == '__main__':
    TelefromApp().run()