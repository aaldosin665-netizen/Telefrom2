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

LIGHT_BG = (0.95, 0.95, 0.95, 1)
DARK_BG = (0.1, 0.1, 0.1, 1)
LIGHT_CARD = (1, 1, 1, 1)
DARK_CARD = (0.2, 0.2, 0.2, 1)
TEXT_LIGHT = (0, 0, 0, 1)
TEXT_DARK = (1, 1, 1, 1)

Window.clearcolor = LIGHT_BG

USER_DATA_FILE = 'user_data.json'
USERS_DB_FILE = 'users_db.json'
CHATS_DB_FILE = 'chats_db.json'

TRANSLATIONS = {
    "ru": {
        "chats": "Чаты", "contacts": "Контакты", "settings": "Настройки", "profile": "Профиль",
        "name_hint": "Ваше имя", "email_hint": "Электронная почта",
        "phone_hint": "Номер телефона", "pass_hint": "Придумайте пароль", "reg_btn": "Зарегистрироваться",
        "login_btn": "У меня уже есть аккаунт",
        "my_profile": "Мой профиль", "name_lbl": "Имя", "phone_lbl": "Номер телефона",
        "id_lbl": "Ваш ID", "logout_btn": "Выйти из аккаунта",
        "dark_theme": "Тёмная тема", "language": "Язык", "notifications": "Уведомления",
        "on": "ВКЛ", "off": "ВЫКЛ", "invite": "Пригласить", "link_copied": "Ссылка скопирована!",
        "ok": "ОК", "search_hint": "Введите номер и нажмите Enter...",
        "user_found": "Пользователь найден!", "not_found": "Пользователь не найден",
        "edit_name": "Изменить имя", "edit_phone": "Изменить номер", "save": "Сохранить", "cancel": "Отмена", "new_name": "Новое имя", "new_phone": "Новый номер",
        "edit_btn": "Изменить",
        "login_title": "Вход в аккаунт", "login_email_hint": "Почта или телефон", "login_pass_hint": "Пароль", "login_submit": "Войти", "no_account": "Нет аккаунта? Зарегистрироваться", "error": "Ошибка", "wrong_data": "Неверная почта/телефон или пароль!",
        "write_msg": "Написать", "type_msg": "Введите сообщение...", "send": "Отправить"
    },
    "en": {
        "chats": "Chats", "contacts": "Contacts", "settings": "Settings", "profile": "Profile",
        "name_hint": "Your name", "email_hint": "Email",
        "phone_hint": "Phone number", "pass_hint": "Create a password", "reg_btn": "Sign Up",
        "login_btn": "I already have an account",
        "my_profile": "My Profile", "name_lbl": "Name", "phone_lbl": "Phone number",
        "id_lbl": "Your ID", "logout_btn": "Log Out",
        "dark_theme": "Dark theme", "language": "Language", "notifications": "Notifications",
        "on": "ON", "off": "OFF", "invite": "Invite", "link_copied": "Link copied!",
        "ok": "OK", "search_hint": "Enter phone and press Enter...",
        "user_found": "User found!", "not_found": "User not found",
        "edit_name": "Edit name", "edit_phone": "Edit phone", "save": "Save", "cancel": "Cancel", "new_name": "New name", "new_phone": "New phone",
        "edit_btn": "Edit",
        "login_title": "Login to account", "login_email_hint": "Email or phone", "login_pass_hint": "Password", "login_submit": "Login", "no_account": "No account? Sign Up", "error": "Error", "wrong_data": "Wrong email/phone or password!",
        "write_msg": "Write", "type_msg": "Type a message...", "send": "Send"
    }
}

def generate_new_id():
    users = []
    if os.path.exists(USERS_DB_FILE):
        try:
            with open(USERS_DB_FILE, 'r', encoding='utf-8') as f:
                users = json.load(f)
        except:
            users = []
            
    max_id = 0
    for u in users:
        if 'id' in u:
            try:
                current_id = int(u['id'])
                if current_id > max_id:
                    max_id = current_id
            except:
                pass
                
    new_id_num = max_id + 1
    if new_id_num > 9999999:
        new_id_num = 1
        
    return str(new_id_num).zfill(7)

def save_user_data(phone, password, name="", email="", birth_date="", user_id=""):
    data = {"phone": phone, "password": password, "name": name, "email": email, "birth_date": birth_date, "id": user_id}
    with open(USER_DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def load_user_data():
    if os.path.exists(USER_DATA_FILE):
        try:
            with open(USER_DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return None
    return None

def add_user_to_db(phone, name, email="", password="", user_id=""):
    users = []
    if os.path.exists(USERS_DB_FILE):
        try:
            with open(USERS_DB_FILE, 'r', encoding='utf-8') as f:
                users = json.load(f)
        except:
            users = []
            
    found = False
    for u in users:
        if u['phone'] == phone:
            u['name'] = name
            u['email'] = email
            u['password'] = password
            u['id'] = user_id
            found = True
            break
    if not found:
        users.append({"phone": phone, "name": name, "email": email, "password": password, "id": user_id})
        
    with open(USERS_DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(users, f, ensure_ascii=False, indent=4)

def find_user_in_db(phone):
    if os.path.exists(USERS_DB_FILE):
        try:
            with open(USERS_DB_FILE, 'r', encoding='utf-8') as f:
                users = json.load(f)
                for u in users:
                    if u['phone'] == phone:
                        return u
        except:
            pass
    return None

def check_login(login_input, password):
    if os.path.exists(USERS_DB_FILE):
        try:
            with open(USERS_DB_FILE, 'r', encoding='utf-8') as f:
                users = json.load(f)
                for u in users:
                    if (u.get('phone') == login_input or u.get('email') == login_input) and u.get('password') == password:
                        return u
        except:
            pass
    return None

def load_messages(chat_id):
    if os.path.exists(CHATS_DB_FILE):
        try:
            with open(CHATS_DB_FILE, 'r', encoding='utf-8') as f:
                all_chats = json.load(f)
                return all_chats.get(chat_id, [])
        except:
            return []
    return []

def save_message(chat_id, sender_phone, text):
    all_chats = {}
    if os.path.exists(CHATS_DB_FILE):
        try:
            with open(CHATS_DB_FILE, 'r', encoding='utf-8') as f:
                all_chats = json.load(f)
        except:
            all_chats = {}
            
    if chat_id not in all_chats:
        all_chats[chat_id] = []
        
    all_chats[chat_id].append({"sender": sender_phone, "text": text})
    
    with open(CHATS_DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(all_chats, f, ensure_ascii=False, indent=4)

def get_chat_id(phone1, phone2):
    return "_".join(sorted([phone1, phone2]))

def get_all_user_chats(my_phone):
    result = []
    if not os.path.exists(CHATS_DB_FILE):
        return result
        
    try:
        with open(CHATS_DB_FILE, 'r', encoding='utf-8') as f:
            all_chats = json.load(f)
    except:
        return result

    for chat_id, messages in all_chats.items():
        if my_phone in chat_id.split("_"):
            parts = chat_id.split("_")
            other_phone = parts[0] if parts[1] == my_phone else parts[1]
            
            user_info = find_user_in_db(other_phone)
            name = user_info['name'] if user_info else other_phone
            
            result.append({"phone": other_phone, "name": name})
            
    return result

# НОВЫЙ КЛАСС: Овальная кнопка для списка чатов
class ChatListButton(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_color = (0, 0, 0, 0) # Убираем стандартный фон
        self.background_normal = ''
        self.color = (0, 0, 0, 1) # Черный текст
        self.font_size = sp(18)
        self.halign = 'left' # Выравнивание текста влево
        self.valign = 'middle'
        
        with self.canvas.before:
            Color(1, 1, 1, 1) # Белый фон кнопки
            self.rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[sp(20)]) # Закругленные края
            
        self.bind(pos=self.update_rect, size=self.update_rect)
        self.bind(size=self.setter('text_size')) # Чтобы текст правильно выравнивался

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size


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
        self.pos_hint = {'right': 0.95, 'y': 0.1}
        self.text = "+"
        self.font_size = sp(40)
        self.bold = True
        self.background_color = (0, 0, 0, 0)
        self.color = (1, 1, 1, 1)

class BottomMenu(BoxLayout):
    def __init__(self, active_tab="chats", **kwargs):
        super().__init__(orientation='horizontal', size_hint=(1, None), height=sp(80), pos_hint={'x': 0, 'y': 0}, padding=(sp(10), sp(5)), **kwargs)
        
        with self.canvas.before:
            Color(1, 1, 1, 1)
            self.rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[sp(25)])
        self.bind(pos=self.update_rect, size=self.update_rect)
        
        self.btn_chats = self.create_menu_btn("chats", "chats", active=(active_tab == "chats"))
        self.btn_contacts = self.create_menu_btn("contacts", "chats", active=False)
        self.btn_settings = self.create_menu_btn("settings", "settings", active=(active_tab == "settings"))
        self.btn_profile = self.create_menu_btn("profile", "profile", active=(active_tab == "profile"))
        
        self.add_widget(self.btn_chats)
        self.add_widget(self.btn_contacts)
        self.add_widget(self.btn_settings)
        self.add_widget(self.btn_profile)
        
        app = App.get_running_app()
        if app:
            app.register_translatable(self.btn_chats, "chats")
            app.register_translatable(self.btn_contacts, "contacts")
            app.register_translatable(self.btn_settings, "settings")
            app.register_translatable(self.btn_profile, "profile")

    def create_menu_btn(self, text_key, screen_name, active=False):
        app = App.get_running_app()
        lang = app.current_lang if app else "ru"
        text = TRANSLATIONS[lang].get(text_key, text_key)
        
        btn = Button(text=text, font_size=sp(14), background_color=(0,0,0,0), color=(0.1, 0.5, 1, 1) if active else (0,0,0,1), bold=active)
        btn.bind(on_press=lambda x: self.go_to(screen_name))
        return btn

    def go_to(self, screen_name):
        app = App.get_running_app()
        if app and app.root:
            if app.root.has_screen(screen_name):
                app.root.current = screen_name

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size

class RegisterScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        main_layout = FloatLayout()
        scroll = ScrollView(size_hint=(1, 1))
        self.layout = BoxLayout(orientation='vertical', spacing=sp(15), padding=(sp(20), sp(20), sp(20), sp(20)), size_hint_y=None)
        self.layout.bind(minimum_height=self.layout.setter('height'))
        
        title = Label(text="Telefrom", font_size=sp(32), color=(0.1, 0.5, 1, 1), bold=True, size_hint=(1, None), height=sp(60))
        self.layout.add_widget(title)
        
        self.name_input = RoundedTextInput(hint_text="")
        self.layout.add_widget(self.name_input)
        self.email_input = RoundedTextInput(hint_text="")
        self.layout.add_widget(self.email_input)
        self.phone_input = RoundedTextInput(hint_text="", input_type='number')
        self.layout.add_widget(self.phone_input)
        self.password_input = RoundedTextInput(hint_text="", password=True)
        self.layout.add_widget(self.password_input)
        
        self.reg_btn = Button(text="", font_size=sp(20), bold=True, size_hint=(1, None), height=sp(55), background_color=(0.3, 0.7, 1, 1), color=(1, 1, 1, 1))
        self.reg_btn.bind(on_press=self.create_account)
        self.layout.add_widget(self.reg_btn)
        
        self.login_screen_btn = Button(text="", font_size=sp(16), size_hint=(1, None), height=sp(40), background_color=(0,0,0,0), color=(0.3, 0.7, 1, 1))
        self.login_screen_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'login'))
        self.layout.add_widget(self.login_screen_btn)
        
        app = App.get_running_app()
        if app:
            app.register_translatable_hint(self.name_input.text_input, "name_hint")
            app.register_translatable_hint(self.email_input.text_input, "email_hint")
            app.register_translatable_hint(self.phone_input.text_input, "phone_hint")
            app.register_translatable_hint(self.password_input.text_input, "pass_hint")
            app.register_translatable(self.reg_btn, "reg_btn")
            app.register_translatable(self.login_screen_btn, "login_btn")
        
        scroll.add_widget(self.layout)
        main_layout.add_widget(scroll)
        self.add_widget(main_layout)

    def create_account(self, instance):
        phone = self.phone_input.text_input.text.strip()
        password = self.password_input.text_input.text
        name = self.name_input.text_input.text.strip()
        email = self.email_input.text_input.text.strip()
        
        if not phone or not password:
            print("❌ Введите телефон и пароль!")
            return
        
        new_id = generate_new_id()
        
        save_user_data(phone=phone, password=password, name=name, email=email, user_id=new_id)
        add_user_to_db(phone, name, email, password, new_id)
        
        print(f"✅ Аккаунт {name} ({phone}) создан! Ваш ID: {new_id}")
        self.manager.current = 'chats'

class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        main_layout = FloatLayout()
        scroll = ScrollView(size_hint=(1, 1))
        self.layout = BoxLayout(orientation='vertical', spacing=sp(15), padding=(sp(20), sp(50), sp(20), sp(20)), size_hint_y=None)
        self.layout.bind(minimum_height=self.layout.setter('height'))
        
        self.title_lbl = Label(font_size=sp(28), color=(0.1, 0.5, 1, 1), bold=True, size_hint=(1, None), height=sp(60))
        self.layout.add_widget(self.title_lbl)
        
        self.login_input = RoundedTextInput(hint_text="")
        self.layout.add_widget(self.login_input)
        self.password_input = RoundedTextInput(hint_text="", password=True)
        self.layout.add_widget(self.password_input)
        
        self.submit_btn = Button(text="", font_size=sp(20), bold=True, size_hint=(1, None), height=sp(55), background_color=(0.3, 0.7, 1, 1), color=(1, 1, 1, 1))
        self.submit_btn.bind(on_press=self.do_login)
        self.layout.add_widget(self.submit_btn)
        
        self.back_btn = Button(text="", font_size=sp(16), size_hint=(1, None), height=sp(40), background_color=(0,0,0,0), color=(0.3, 0.7, 1, 1))
        self.back_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'register'))
        self.layout.add_widget(self.back_btn)
        
        app = App.get_running_app()
        if app:
            app.register_translatable(self.title_lbl, "login_title")
            app.register_translatable_hint(self.login_input.text_input, "login_email_hint")
            app.register_translatable_hint(self.password_input.text_input, "login_pass_hint")
            app.register_translatable(self.submit_btn, "login_submit")
            app.register_translatable(self.back_btn, "no_account")
        
        scroll.add_widget(self.layout)
        main_layout.add_widget(scroll)
        self.add_widget(main_layout)

    def do_login(self, instance):
        login_input = self.login_input.text_input.text.strip()
        password = self.password_input.text_input.text
        
        if not login_input or not password:
            return
            
        user = check_login(login_input, password)
        
        if user:
            save_user_data(phone=user['phone'], password=user['password'], name=user['name'], email=user.get('email', ''), user_id=user.get('id', ''))
            print(f"✅ Успешный вход: {user['name']}")
            self.manager.current = 'chats'
        else:
            app = App.get_running_app()
            lang = app.current_lang if app else "ru"
            
            content = BoxLayout(orientation='vertical', spacing=sp(10), padding=sp(10))
            label = Label(text=TRANSLATIONS[lang]["wrong_data"], halign='center', valign='middle', color=(0, 0, 0, 1))
            btn_close = Button(text=TRANSLATIONS[lang]["ok"], size_hint=(1, None), height=sp(50), background_color=(0.3, 0.7, 1, 1), color=(1, 1, 1, 1))
            content.add_widget(label)
            content.add_widget(btn_close)
            popup = Popup(title=TRANSLATIONS[lang]["error"], content=content, size_hint=(0.8, 0.3), background_color=(1, 1, 1, 1))
            btn_close.bind(on_release=popup.dismiss)
            popup.open()

class ChatsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        main_layout = FloatLayout()
        
        top_layout = BoxLayout(orientation='vertical', size_hint=(1, None), height=sp(180), pos_hint={'top': 1})
        app_name = Label(text="Telefrom", font_size=sp(24), color=(0.1, 0.5, 1, 1), bold=True, size_hint=(1, None), height=sp(50))
        top_layout.add_widget(app_name)
        top_layout.add_widget(Widget(size_hint=(1, None), height=sp(15)))
        
        search_card = BoxLayout(size_hint=(1, None), height=sp(70), padding=(sp(20), sp(5), sp(20), sp(5)))
        
        search_container = BoxLayout(orientation='horizontal', size_hint=(1, 1), padding=sp(2))
        with search_container.canvas.before:
            self.search_bg_color = Color(1, 1, 1, 1)
            self.search_rect = RoundedRectangle(pos=search_container.pos, size=search_container.size, radius=[sp(20)])
        search_container.bind(pos=self.update_search_rect, size=self.update_search_rect)
        
        self.search_input = TextInput(
            hint_text="",
            multiline=False, font_size=sp(18),
            background_normal='', background_active='', background_color=(0, 0, 0, 0),
            padding=(sp(15), sp(15)), cursor_color=(0, 0, 0, 1)
        )
        self.search_input.bind(on_text_validate=self.do_search)
        search_container.add_widget(self.search_input)
        
        search_card.add_widget(search_container)
        top_layout.add_widget(search_card)
        
        main_layout.add_widget(top_layout)
        
        self.scroll = ScrollView(size_hint=(1, None), pos_hint={'top': 0.75}, height=Window.height * 0.55)
        self.chats_list_layout = BoxLayout(orientation='vertical', spacing=sp(10), padding=sp(10), size_hint_y=None)
        self.chats_list_layout.bind(minimum_height=self.chats_list_layout.setter('height'))
        self.scroll.add_widget(self.chats_list_layout)
        main_layout.add_widget(self.scroll)
        
        self.fab = FloatingPlusButton()
        self.fab.bind(on_press=self.on_add_chat)
        main_layout.add_widget(self.fab)
        main_layout.add_widget(BottomMenu(active_tab="chats"))
        
        app = App.get_running_app()
        if app:
            app.register_translatable_hint(self.search_input, "search_hint")
            
        self.add_widget(main_layout)

    def on_enter(self):
        self.load_chats_list()

    def load_chats_list(self):
        self.chats_list_layout.clear_widgets()
        
        my_data = load_user_data() or {}
        my_phone = my_data.get('phone', '')
        
        if not my_phone:
            return
            
        chats = get_all_user_chats(my_phone)
        
        if not chats:
            self.chats_list_layout.add_widget(Label(text="Нет активных чатов", color=(0.5, 0.5, 0.5, 1), size_hint=(1, None), height=sp(40)))
            return
            
        for chat in chats:
            # ИСПОЛЬЗУЕМ НОВУЮ ОВАЛЬНУЮ КНОПКУ
            btn = ChatListButton(
                text=f"  {chat['name']}", 
                size_hint=(1, None), 
                height=sp(60)
            )
            btn.bind(on_press=lambda instance, user=chat: self.open_specific_chat(user))
            self.chats_list_layout.add_widget(btn)

    def open_specific_chat(self, user):
        chat_screen = self.manager.get_screen('chat')
        chat_screen.setup_chat(user)
        self.manager.current = 'chat'

    def update_search_rect(self, instance, value):
        self.search_rect.pos = instance.pos
        self.search_rect.size = instance.size

    def do_search(self, instance):
        search_phone = instance.text.strip()
        if not search_phone:
            return
            
        app = App.get_running_app()
        lang = app.current_lang if app else "ru"
        
        user = find_user_in_db(search_phone)
        
        content = BoxLayout(orientation='vertical', spacing=sp(10), padding=sp(10))
        
        if user:
            result_text = f"{TRANSLATIONS[lang]['user_found']}\n\nИмя: {user['name']}\nНомер: {user['phone']}\nID: {user.get('id', 'Не указан')}"
        else:
            result_text = f"{TRANSLATIONS[lang]['not_found']}\n{search_phone}"
            
        label = Label(text=result_text, halign='center', valign='middle', color=(0, 0, 0, 1))
        label.bind(size=label.setter('text_size'))
        content.add_widget(label)
        
        if user:
            btn_write = Button(text=TRANSLATIONS[lang]["write_msg"], size_hint=(1, None), height=sp(50), background_color=(0.3, 0.7, 1, 1), color=(1, 1, 1, 1))
            content.add_widget(btn_write)
            
        btn_close = Button(text=TRANSLATIONS[lang]["ok"], size_hint=(1, None), height=sp(50), background_color=(0.8, 0.8, 0.8, 1), color=(0, 0, 0, 1))
        content.add_widget(btn_close)
        
        popup = Popup(title=TRANSLATIONS[lang]["invite"], content=content, size_hint=(0.8, 0.5), background_color=(1, 1, 1, 1))
        btn_close.bind(on_release=popup.dismiss)
        
        if user:
            def open_chat(inst):
                popup.dismiss()
                self.open_specific_chat(user)
                
            btn_write.bind(on_release=open_chat)
            
        popup.open()
        instance.text = ""

    def on_add_chat(self, instance):
        app = App.get_running_app()
        lang = app.current_lang if app else "ru"
        try: Clipboard.copy("Привет! Присоединяйся ко мне в новом мессенджере Telefrom!")
        except: pass
        
        content = BoxLayout(orientation='vertical', spacing=sp(10), padding=sp(10))
        label = Label(text=TRANSLATIONS[lang]["link_copied"], halign='center', valign='middle', color=(0, 0, 0, 1))
        btn_close = Button(text=TRANSLATIONS[lang]["ok"], size_hint=(1, None), height=sp(50), background_color=(0.3, 0.7, 1, 1), color=(1, 1, 1, 1))
        content.add_widget(label)
        content.add_widget(btn_close)
        popup = Popup(title=TRANSLATIONS[lang]["invite"], content=content, size_hint=(0.8, 0.4), background_color=(1, 1, 1, 1))
        btn_close.bind(on_release=popup.dismiss)
        popup.open()

class ChatScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.chat_user = None 
        
        main_layout = FloatLayout()
        
        top_bar = BoxLayout(orientation='horizontal', size_hint=(1, None), height=sp(60), pos_hint={'top': 1}, padding=(sp(10), sp(5)))
        with top_bar.canvas.before:
            Color(1, 1, 1, 1)
            self.top_rect = RoundedRectangle(pos=top_bar.pos, size=top_bar.size, radius=[sp(15)])
        top_bar.bind(pos=lambda obj, val: setattr(self.top_rect, 'pos', obj.pos), size=lambda obj, val: setattr(self.top_rect, 'size', obj.size))
        
        btn_back = Button(text="<", size_hint=(None, 1), width=sp(40), background_color=(0,0,0,0), color=(0.1, 0.5, 1, 1), font_size=sp(24))
        btn_back.bind(on_press=lambda x: setattr(self.manager, 'current', 'chats'))
        top_bar.add_widget(btn_back)
        
        self.chat_title = Label(text="", font_size=sp(18), bold=True, color=(0, 0, 0, 1))
        top_bar.add_widget(self.chat_title)
        
        main_layout.add_widget(top_bar)
        
        self.scroll = ScrollView(size_hint=(1, None), pos_hint={'top': 0.88}, height=Window.height * 0.65)
        self.messages_layout = BoxLayout(orientation='vertical', spacing=sp(10), padding=sp(10), size_hint_y=None)
        self.messages_layout.bind(minimum_height=self.messages_layout.setter('height'))
        self.scroll.add_widget(self.messages_layout)
        main_layout.add_widget(self.scroll)
        
        bottom_bar = BoxLayout(orientation='horizontal', size_hint=(1, None), height=sp(60), pos_hint={'x': 0, 'y': 0}, padding=(sp(10), sp(5)), spacing=sp(5))
        
        input_container = BoxLayout(size_hint=(0.8, 1), padding=sp(2))
        with input_container.canvas.before:
            Color(1, 1, 1, 1)
            self.input_rect = RoundedRectangle(pos=input_container.pos, size=input_container.size, radius=[sp(20)])
        input_container.bind(pos=lambda obj, val: setattr(self.input_rect, 'pos', obj.pos), size=lambda obj, val: setattr(self.input_rect, 'size', obj.size))
        
        self.msg_input = TextInput(
            hint_text="", multiline=False, font_size=sp(16),
            background_normal='', background_active='', background_color=(0,0,0,0),
            padding=(sp(10), sp(10))
        )
        input_container.add_widget(self.msg_input)
        bottom_bar.add_widget(input_container)
        
        self.send_btn = Button(text="", size_hint=(0.2, 1), background_color=(0.3, 0.7, 1, 1), background_normal='', color=(1,1,1,1))
        self.send_btn.bind(on_press=self.send_message)
        bottom_bar.add_widget(self.send_btn)
        
        main_layout.add_widget(bottom_bar)
        self.add_widget(main_layout)
        
        app = App.get_running_app()
        if app:
            app.register_translatable_hint(self.msg_input, "type_msg")
            app.register_translatable(self.send_btn, "send")

    def setup_chat(self, user):
        self.chat_user = user
        self.chat_title.text = user['name']
        self.load_chat_history()

    def load_chat_history(self):
        self.messages_layout.clear_widgets()
        
        if not self.chat_user:
            return
            
        my_data = load_user_data() or {}
        my_phone = my_data.get('phone', '')
        
        chat_id = get_chat_id(my_phone, self.chat_user['phone'])
        messages = load_messages(chat_id)
        
        for msg in messages:
            is_me = (msg['sender'] == my_phone)
            self.add_message_bubble(msg['text'], is_me)

    def add_message_bubble(self, text, is_me):
        bubble_layout = BoxLayout(orientation='horizontal', size_hint=(1, None), height=sp(50))
        
        if is_me:
            bubble_layout.add_widget(Widget()) 
            
        bubble = BoxLayout(size_hint=(0.7, 1), padding=sp(10))
        color = (0.3, 0.7, 1, 1) if is_me else (1, 1, 1, 1)
        text_color = (1, 1, 1, 1) if is_me else (0, 0, 0, 1)
        
        with bubble.canvas.before:
            Color(*color)
            bubble_rect = RoundedRectangle(pos=bubble.pos, size=bubble.size, radius=[sp(15)])
        bubble.bind(pos=lambda obj, val: setattr(bubble_rect, 'pos', obj.pos), size=lambda obj, val: setattr(bubble_rect, 'size', obj.size))
        
        lbl = Label(text=text, color=text_color, size_hint=(1, 1), halign='left')
        lbl.bind(size=lbl.setter('text_size'))
        bubble.add_widget(lbl)
        
        bubble_layout.add_widget(bubble)
        
        if not is_me:
            bubble_layout.add_widget(Widget()) 
            
        self.messages_layout.add_widget(bubble_layout)

    def send_message(self, instance):
        text = self.msg_input.text.strip()
        if not text or not self.chat_user:
            return
            
        my_data = load_user_data() or {}
        my_phone = my_data.get('phone', '')
        
        chat_id = get_chat_id(my_phone, self.chat_user['phone'])
        save_message(chat_id, my_phone, text)
        
        self.msg_input.text = ""
        self.load_chat_history()


class ProfileScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        main_layout = FloatLayout()
        
        saved_data = load_user_data() or {}
        self.user_name = saved_data.get('name', 'Не указано')
        self.user_phone = saved_data.get('phone', 'Не указано')
        self.user_id = saved_data.get('id', '0000001')
        
        self.center_layout = BoxLayout(orientation='vertical', size_hint=(0.85, 0.55), pos_hint={'center_x': 0.5, 'center_y': 0.5}, spacing=sp(15), padding=sp(15))
        
        with self.center_layout.canvas.before:
            self.card_color = Color(1, 1, 1, 1)
            self.rect = RoundedRectangle(pos=self.center_layout.pos, size=self.center_layout.size, radius=[sp(20)])
        self.center_layout.bind(pos=self.update_rect, size=self.update_rect)
        
        self.title_lbl = Label(text="Мой профиль", font_size=sp(22), bold=True, color=(0.1, 0.5, 1, 1), size_hint=(1, None), height=sp(40))
        self.center_layout.add_widget(self.title_lbl)
        
        id_row = BoxLayout(orientation='horizontal', size_hint=(1, None), height=sp(40))
        self.id_label = Label(text="ID:", font_size=sp(14), color=(0.5, 0.5, 0.5, 1), size_hint=(0.3, 1), halign='left')
        self.id_label.bind(size=self.id_label.setter('text_size'))
        self.id_value = Label(text=self.user_id, font_size=sp(18), color=(0.1, 0.5, 1, 1), bold=True, size_hint=(0.7, 1), halign='left')
        self.id_value.bind(size=self.id_value.setter('text_size'))
        id_row.add_widget(self.id_label)
        id_row.add_widget(self.id_value)
        self.center_layout.add_widget(id_row)
        
        name_row = BoxLayout(orientation='horizontal', size_hint=(1, None), height=sp(60), spacing=sp(10))
        name_block = BoxLayout(orientation='vertical')
        self.name_label = Label(text="Имя", font_size=sp(14), color=(0.5, 0.5, 0.5, 1), halign='left')
        self.name_label.bind(size=self.name_label.setter('text_size'))
        self.name_value = Label(text=self.user_name, font_size=sp(20), color=(0, 0, 0, 1), bold=True, halign='left')
        self.name_value.bind(size=self.name_value.setter('text_size'))
        name_block.add_widget(self.name_label)
        name_block.add_widget(self.name_value)
        name_row.add_widget(name_block)
        
        self.btn_edit_name = Button(text="Изменить", size_hint=(None, None), size=(sp(80), sp(40)), background_color=(0.3, 0.7, 1, 1), background_normal='', color=(1, 1, 1, 1), font_size=sp(14))
        self.btn_edit_name.bind(on_press=self.edit_name)
        name_row.add_widget(self.btn_edit_name)
        self.center_layout.add_widget(name_row)
        
        line = Widget(size_hint=(1, None), height=sp(1))
        with line.canvas:
            Color(0.8, 0.8, 0.8, 1)
            RoundedRectangle(pos=line.pos, size=line.size)
        self.center_layout.add_widget(line)
        
        phone_row = BoxLayout(orientation='horizontal', size_hint=(1, None), height=sp(60), spacing=sp(10))
        phone_block = BoxLayout(orientation='vertical')
        self.phone_label = Label(text="Номер телефона", font_size=sp(14), color=(0.5, 0.5, 0.5, 1), halign='left')
        self.phone_label.bind(size=self.phone_label.setter('text_size'))
        self.phone_value = Label(text=self.user_phone, font_size=sp(20), color=(0, 0, 0, 1), bold=True, halign='left')
        self.phone_value.bind(size=self.phone_value.setter('text_size'))
        phone_block.add_widget(self.phone_label)
        phone_block.add_widget(self.phone_value)
        phone_row.add_widget(phone_block)
        
        self.btn_edit_phone = Button(text="Изменить", size_hint=(None, None), size=(sp(80), sp(40)), background_color=(0.3, 0.7, 1, 1), background_normal='', color=(1, 1, 1, 1), font_size=sp(14))
        self.btn_edit_phone.bind(on_press=self.edit_phone)
        phone_row.add_widget(self.btn_edit_phone)
        self.center_layout.add_widget(phone_row)
        
        self.logout_btn = Button(text="", font_size=sp(16), bold=True, size_hint=(1, None), height=sp(45), background_color=(0.9, 0.2, 0.2, 1), background_normal='', color=(1, 1, 1, 1))
        self.logout_btn.bind(on_press=self.logout)
        self.center_layout.add_widget(self.logout_btn)
        
        app = App.get_running_app()
        if app:
            app.register_translatable(self.title_lbl, "my_profile")
            app.register_translatable(self.id_label, "id_lbl")
            app.register_translatable(self.name_label, "name_lbl")
            app.register_translatable(self.phone_label, "phone_lbl")
            app.register_translatable(self.btn_edit_name, "edit_btn")
            app.register_translatable(self.btn_edit_phone, "edit_btn")
            app.register_translatable(self.logout_btn, "logout_btn")
        
        main_layout.add_widget(self.center_layout)
        main_layout.add_widget(BottomMenu(active_tab="profile"))
        self.add_widget(main_layout)

    def update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size

    def edit_name(self, instance):
        app = App.get_running_app()
        lang = app.current_lang if app else "ru"
        
        content = BoxLayout(orientation='vertical', spacing=sp(10), padding=sp(10))
        input_field = TextInput(text=self.user_name, multiline=False, size_hint=(1, None), height=sp(40))
        
        btn_layout = BoxLayout(orientation='horizontal', spacing=sp(10), size_hint=(1, None), height=sp(50))
        btn_cancel = Button(text=TRANSLATIONS[lang]["cancel"])
        btn_save = Button(text=TRANSLATIONS[lang]["save"], background_color=(0.1, 0.6, 1, 1))
        
        btn_layout.add_widget(btn_cancel)
        btn_layout.add_widget(btn_save)
        
        content.add_widget(Label(text=TRANSLATIONS[lang]["new_name"], color=(1, 1, 1, 1)))
        content.add_widget(input_field)
        content.add_widget(btn_layout)
        
        popup = Popup(title=TRANSLATIONS[lang]["edit_name"], content=content, size_hint=(0.8, 0.4), background_color=(0.2, 0.2, 0.2, 1))
        
        def save_changes(inst):
            new_name = input_field.text.strip()
            if new_name:
                self.user_name = new_name
                self.name_value.text = new_name
                saved = load_user_data() or {}
                save_user_data(phone=saved.get('phone', ''), password=saved.get('password', ''), name=new_name, email=saved.get('email', ''), birth_date=saved.get('birth_date', ''), user_id=saved.get('id', ''))
                add_user_to_db(saved.get('phone', ''), new_name, saved.get('email', ''), saved.get('password', ''), saved.get('id', ''))
            popup.dismiss()

        btn_cancel.bind(on_release=popup.dismiss)
        btn_save.bind(on_release=save_changes)
        popup.open()

    def edit_phone(self, instance):
        app = App.get_running_app()
        lang = app.current_lang if app else "ru"
        
        content = BoxLayout(orientation='vertical', spacing=sp(10), padding=sp(10))
        input_field = TextInput(text=self.user_phone, multiline=False, size_hint=(1, None), height=sp(40), input_type='number')
        
        btn_layout = BoxLayout(orientation='horizontal', spacing=sp(10), size_hint=(1, None), height=sp(50))
        btn_cancel = Button(text=TRANSLATIONS[lang]["cancel"])
        btn_save = Button(text=TRANSLATIONS[lang]["save"], background_color=(0.1, 0.6, 1, 1))
        
        btn_layout.add_widget(btn_cancel)
        btn_layout.add_widget(btn_save)
        
        content.add_widget(Label(text=TRANSLATIONS[lang]["new_phone"], color=(1, 1, 1, 1)))
        content.add_widget(input_field)
        content.add_widget(btn_layout)
        
        popup = Popup(title=TRANSLATIONS[lang]["edit_phone"], content=content, size_hint=(0.8, 0.4), background_color=(0.2, 0.2, 0.2, 1))
        
        def save_changes(inst):
            new_phone = input_field.text.strip()
            if new_phone:
                self.user_phone = new_phone
                self.phone_value.text = new_phone
                saved = load_user_data() or {}
                save_user_data(phone=new_phone, password=saved.get('password', ''), name=saved.get('name', ''), email=saved.get('email', ''), birth_date=saved.get('birth_date', ''), user_id=saved.get('id', ''))
                add_user_to_db(new_phone, saved.get('name', ''), saved.get('email', ''), saved.get('password', ''), saved.get('id', ''))
            popup.dismiss()

        btn_cancel.bind(on_release=popup.dismiss)
        btn_save.bind(on_release=save_changes)
        popup.open()

    def logout(self, instance):
        if os.path.exists(USER_DATA_FILE):
            os.remove(USER_DATA_FILE)
            
        self.user_name = ""
        self.user_phone = ""
        self.user_id = ""
        self.name_value.text = ""
        self.phone_value.text = ""
        self.id_value.text = ""
        
        self.manager.current = 'register'
        print("✅ Вы вышли из аккаунта.")

class SettingsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        main_layout = FloatLayout()
        
        self.settings_layout = BoxLayout(orientation='vertical', size_hint=(0.85, 0.5), pos_hint={'center_x': 0.5, 'center_y': 0.5}, spacing=sp(20), padding=sp(20))
        
        with self.settings_layout.canvas.before:
            self.card_color = Color(1, 1, 1, 1)
            self.rect = RoundedRectangle(pos=self.settings_layout.pos, size=self.settings_layout.size, radius=[sp(20)])
        self.settings_layout.bind(pos=self.update_rect, size=self.update_rect)
        
        self.title_lbl = Label(font_size=sp(24), bold=True, color=(0.1, 0.5, 1, 1), size_hint=(1, None), height=sp(40))
        self.settings_layout.add_widget(self.title_lbl)
        
        theme_block = BoxLayout(orientation='horizontal', size_hint=(1, None), height=sp(60))
        self.theme_lbl = Label(font_size=sp(16), color=(0,0,0,1), size_hint=(0.6, 1))
        theme_block.add_widget(self.theme_lbl)
        
        self.theme_btn = Button(text="", size_hint=(0.4, None), height=sp(40), background_color=(0.8, 0.8, 0.8, 1), background_normal='', color=(1,1,1,1))
        self.theme_btn.bind(on_press=self.toggle_theme)
        theme_block.add_widget(self.theme_btn)
        self.settings_layout.add_widget(theme_block)
        
        lang_block = BoxLayout(orientation='horizontal', size_hint=(1, None), height=sp(60))
        self.lang_lbl = Label(font_size=sp(16), color=(0,0,0,1), size_hint=(0.6, 1))
        lang_block.add_widget(self.lang_lbl)
        
        self.lang_btn = Button(text="РУССКИЙ", size_hint=(0.4, None), height=sp(40), background_color=(0.3, 0.7, 1, 1), background_normal='', color=(1,1,1,1))
        self.lang_btn.bind(on_press=self.toggle_lang)
        lang_block.add_widget(self.lang_btn)
        self.settings_layout.add_widget(lang_block)
        
        notif_block = BoxLayout(orientation='horizontal', size_hint=(1, None), height=sp(60))
        self.notif_lbl = Label(font_size=sp(16), color=(0,0,0,1), size_hint=(0.6, 1))
        notif_block.add_widget(self.notif_lbl)
        
        self.notif_btn = Button(text="ВКЛ", size_hint=(0.4, None), height=sp(40), background_color=(0.3, 0.7, 1, 1), background_normal='', color=(1,1,1,1))
        self.notif_btn.bind(on_press=self.toggle_notifications)
        notif_block.add_widget(self.notif_btn)
        self.settings_layout.add_widget(notif_block)
        
        app = App.get_running_app()
        if app:
            app.register_translatable(self.title_lbl, "settings")
            app.register_translatable(self.theme_lbl, "dark_theme")
            app.register_translatable(self.lang_lbl, "language")
            app.register_translatable(self.notif_lbl, "notifications")
            app.register_translatable(self.notif_btn, "on")
        
        main_layout.add_widget(self.settings_layout)
        main_layout.add_widget(BottomMenu(active_tab="settings"))
        self.add_widget(main_layout)

    def update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size
        
    def toggle_theme(self, instance):
        app = App.get_running_app()
        lang = app.current_lang if app else "ru"
        
        if self.theme_btn.background_color == [0.3, 0.7, 1, 1]:
            self.theme_btn.background_color = (0.8, 0.8, 0.8, 1)
            self.theme_btn.text = TRANSLATIONS[lang]["off"]
            Window.clearcolor = LIGHT_BG
            self.card_color.rgba = LIGHT_CARD
            self.theme_lbl.color = TEXT_LIGHT
            self.lang_lbl.color = TEXT_LIGHT
            self.notif_lbl.color = TEXT_LIGHT
            self.title_lbl.color = (0.1, 0.5, 1, 1)
        else:
            self.theme_btn.background_color = (0.3, 0.7, 1, 1)
            self.theme_btn.text = TRANSLATIONS[lang]["on"]
            Window.clearcolor = DARK_BG
            self.card_color.rgba = DARK_CARD
            self.theme_lbl.color = TEXT_DARK
            self.lang_lbl.color = TEXT_DARK
            self.notif_lbl.color = TEXT_DARK
            self.title_lbl.color = (0.3, 0.7, 1, 1)

    def toggle_lang(self, instance):
        app = App.get_running_app()
        if app:
            app.change_language()
            lang = app.current_lang
            self.theme_btn.text = TRANSLATIONS[lang]["on"] if self.theme_btn.background_color == [0.3, 0.7, 1, 1] else TRANSLATIONS[lang]["off"]
            self.notif_btn.text = TRANSLATIONS[lang]["on"] if self.notif_btn.background_color == [0.3, 0.7, 1, 1] else TRANSLATIONS[lang]["off"]

    def toggle_notifications(self, instance):
        app = App.get_running_app()
        lang = app.current_lang if app else "ru"
        if self.notif_btn.background_color == [0.3, 0.7, 1, 1]:
            self.notif_btn.background_color = (0.8, 0.8, 0.8, 1)
            self.notif_btn.text = TRANSLATIONS[lang]["off"]
        else:
            self.notif_btn.background_color = (0.3, 0.7, 1, 1)
            self.notif_btn.text = TRANSLATIONS[lang]["on"]


class TelefromApp(App):
    current_lang = "ru"
    translatables = [] 
    translatable_hints = [] 

    def register_translatable(self, widget, key):
        self.translatables.append((widget, key))

    def register_translatable_hint(self, widget, key):
        self.translatable_hints.append((widget, key))

    def change_language(self):
        self.current_lang = "en" if self.current_lang == "ru" else "ru"
        
        for widget, key in self.translatables:
            widget.text = TRANSLATIONS[self.current_lang].get(key, key)
            
        for widget, key in self.translatable_hints:
            widget.hint_text = TRANSLATIONS[self.current_lang].get(key, key)
            
        if self.root and self.root.has_screen('settings'):
            settings_screen = self.root.get_screen('settings')
            if self.current_lang == "ru":
                settings_screen.lang_btn.text = "РУССКИЙ"
            else:
                settings_screen.lang_btn.text = "ENGLISH"

    def on_start(self):
        self.change_language()  
        self.change_language()  

    def build(self):
        self.title = "Telefrom"
        sm = ScreenManager()
        
        sm.add_widget(RegisterScreen(name='register'))
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(ChatsScreen(name='chats'))
        sm.add_widget(ChatScreen(name='chat'))
        sm.add_widget(ProfileScreen(name='profile'))
        sm.add_widget(SettingsScreen(name='settings'))
        
        saved_data = load_user_data()
        if saved_data and saved_data.get('phone'):
            sm.current = 'chats'
        else:
            sm.current = 'register'
            
        return sm

if __name__ == '__main__':
    TelefromApp().run()
