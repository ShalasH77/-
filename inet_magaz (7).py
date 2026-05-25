import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime
import json
import os
import hashlib
import random

class Product:
    def __init__(self, id, name, price, description, stock, category="Разное", color=None, rating=4.5, reviews=0):
        self.id = id
        self.name = name
        self.price = price
        self.description = description
        self.stock = stock
        self.category = category
        self.color = color
        self.rating = rating
        self.reviews = reviews

class ShoppingCart:
    def __init__(self):
        self.items = []
    
    def add_item(self, product, quantity):
        for item in self.items:
            if item['product'].id == product.id:
                item['quantity'] += quantity
                return
        self.items.append({'product': product, 'quantity': quantity})
    
    def remove_item(self, product_id):
        self.items = [item for item in self.items if item['product'].id != product_id]
    
    def update_quantity(self, product_id, quantity):
        for item in self.items:
            if item['product'].id == product_id:
                if quantity <= 0:
                    self.remove_item(product_id)
                else:
                    item['quantity'] = quantity
                return
    
    def get_total(self):
        return sum(item['product'].price * item['quantity'] for item in self.items)
    
    def clear(self):
        self.items = []
    
    def get_items_count(self):
        return sum(item['quantity'] for item in self.items)

class OnlineStore:
    def __init__(self, root):
        self.root = root
        self.root.title("MagaZina - Интернет-магазин")
        self.root.geometry("1400x800")
        self.root.configure(bg="#f5f5f5")
        
        # Инициализация продуктов
        self.products = self.init_products()
        self.cart = ShoppingCart()
        self.current_user = None
        
        # Загрузка данных пользователей
        self.users = self.load_users()
        
        # Создание интерфейса
        self.create_widgets()
        
        # Отображение продуктов
        self.display_products()
    
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def init_products(self):
        colors = {
            "Электроника": "#54a7df",
            "Аудио": "#e47165",
            "Комплектующие": "#4dca81",
            "Накопители": "#bda74e",
            "Аксессуары": "#9b59b6",
            "Сетевое": "#44ac97",
            "Офис": "#c78851",
            "BTS": "#804b97",
            "Церковь": "#a85150",
            "Лучший": "#ff6bda"
        }
        
        products_data = [
            # Электроника
            Product(1, "Ноутбук Lenovo Legion 5", 85000, 
                   "Игровой ноутбук с RTX 3060, 16GB RAM, 512GB SSD", 
                   8, "Электроника", colors["Электроника"], 4.8, 125),
            Product(2, "Ноутбук ASUS ZenBook", 65000, 
                   "Ультрабук с OLED экраном, 16GB RAM, 1TB SSD", 
                   5, "Электроника", colors["Электроника"], 4.7, 89),
            Product(3, "Смартфон iPhone 14", 85000, 
                   "128GB, синий, отличная камера 48MP", 
                   12, "Электроника", colors["Электроника"], 4.9, 234),
            Product(4, "Смартфон Samsung Galaxy S23", 70000, 
                   "256GB, 8GB RAM, 50MP камера", 
                   15, "Электроника", colors["Электроника"], 4.8, 178),
            Product(5, "Смартфон Xiaomi 13 Pro", 45000, 
                   "12GB RAM, 256GB, 120Hz AMOLED", 
                   20, "Электроника", colors["Электроника"], 4.6, 156),
            Product(6, "Планшет iPad Air", 55000, 
                   "10.9 дюймов, 64GB, Wi-Fi", 
                   7, "Электроника", colors["Электроника"], 4.9, 98),
            Product(7, "Планшет Samsung Tab S8", 50000, 
                   "11 дюймов, 128GB, S Pen в комплекте", 
                   6, "Электроника", colors["Электроника"], 4.7, 67),
            
            # Аудио
            Product(8, "Наушники Sony WH-1000XM5", 30000, 
                   "Беспроводные с шумоподавлением, 30ч работы", 
                   18, "Аудио", colors["Аудио"], 4.9, 345),
            Product(9, "Наушники AirPods Pro 2", 25000, 
                   "Пространственное аудио, шумоподавление", 
                   22, "Аудио", colors["Аудио"], 4.8, 456),
            Product(10, "Колонка JBL Charge 5", 15000, 
                    "Влагозащита IP67, 20ч работы", 
                    14, "Аудио", colors["Аудио"], 4.7, 234),
            Product(11, "Наушники HyperX Cloud II", 12000, 
                    "Игровые с 7.1 звуком", 
                    25, "Аудио", colors["Аудио"], 4.6, 189),
            
            # Комплектующие для ПК
            Product(12, "Клавиатура Logitech G915", 18000, 
                    "Механическая, беспроводная, RGB", 
                    10, "Комплектующие", colors["Комплектующие"], 4.8, 123),
            Product(13, "Клавиатура Razer BlackWidow", 12000, 
                    "Механическая, с подсветкой Chroma", 
                    15, "Комплектующие", colors["Комплектующие"], 4.7, 98),
            Product(14, "Мышь Logitech G502", 8000, 
                    "Игровая, 11 программируемых кнопок", 
                    20, "Комплектующие", colors["Комплектующие"], 4.9, 234),
            Product(15, "Мышь Razer DeathAdder", 6500, 
                    "Эргономичная, 16000 DPI", 
                    18, "Комплектующие", colors["Комплектующие"], 4.8, 178),
            Product(16, "Монитор Samsung Odyssey G7", 45000, 
                    "27 дюймов, 240Hz, 1ms, QLED", 
                    5, "Комплектующие", colors["Комплектующие"], 4.9, 67),
            Product(17, "Монитор LG UltraGear", 35000, 
                    "27 дюймов, 144Hz, IPS", 
                    8, "Комплектующие", colors["Комплектующие"], 4.7, 89),
            
            # Накопители
            Product(18, "SSD Samsung 980 Pro 1TB", 12000, 
                    "NVMe M.2, скорость чтения 7000MB/s", 
                    30, "Накопители", colors["Накопители"], 4.9, 456),
            Product(19, "Внешний SSD Samsung T7 1TB", 10000, 
                    "USB 3.2, скорость 1050MB/s", 
                    25, "Накопители", colors["Накопители"], 4.8, 234),
            Product(20, "Внешний HDD 2TB", 6500, 
                    "USB 3.0, портативный", 
                    20, "Накопители", colors["Накопители"], 4.6, 123),
            
            # Аксессуары
            Product(21, "Умные часы Apple Watch SE", 30000, 
                    "GPS, 40mm, отслеживание активности", 
                    10, "Аксессуары", colors["Аксессуары"], 4.8, 234),
            Product(22, "Умные часы Samsung Galaxy Watch 5", 25000, 
                    "Сапфировое стекло, отслеживание сна", 
                    12, "Аксессуары", colors["Аксессуары"], 4.7, 178),
            Product(23, "Фитнес-браслет Xiaomi Mi Band 8", 3500, 
                    "1.62 дюйма, AMOLED, 14 дней работы", 
                    40, "Аксессуары", colors["Аксессуары"], 4.8, 567),
            Product(24, "Чехол для iPhone 14", 1500, 
                    "Силиконовый, с MagSafe", 
                    50, "Аксессуары", colors["Аксессуары"], 4.5, 890),
            
            # Сетевое оборудование
            Product(25, "Роутер TP-Link Archer AX50", 8000, 
                    "Wi-Fi 6, 4 антенны, MU-MIMO", 
                    12, "Сетевое", colors["Сетевое"], 4.7, 89),
            Product(26, "Wi-Fi адаптер TP-Link", 1500, 
                    "USB 3.0, 1200Mbps, dual-band", 
                    30, "Сетевое", colors["Сетевое"], 4.6, 67),
            
            # Офис и учеба
            Product(27, "Принтер HP LaserJet", 12000, 
                    "Черно-белая печать, Wi-Fi", 
                    8, "Офис", colors["Офис"], 4.7, 56),
            Product(28, "Сканер Epson Perfection", 8000, 
                    "4800 dpi, планшетный", 
                    5, "Офис", colors["Офис"], 4.6, 34),
            Product(29, "Настольная лампа Xiaomi", 2500, 
                    "Светодиодная, регулировка яркости", 
                    25, "Офис", colors["Офис"], 4.8, 123),
            Product(30, "Офисное кресло", 15000, 
                    "Эргономичное, сетчатая спинка", 
                    10, "Офис", colors["Офис"], 4.7, 89),
            
            # BTS мерч
            Product(31, "BTS - Album 'BE' (Deluxe Edition)", 4500, 
                   "Альбом BTS 'BE' в делюкс-издании", 
                   50, "BTS", colors["BTS"], 4.9, 567),
            Product(32, "BTS - Album 'Map of the Soul: 7'", 3500, 
                   "Альбом BTS 'Map of the Soul: 7'", 
                   60, "BTS", colors["BTS"], 4.9, 678),
            Product(33, "BTS - Album 'Love Yourself: Answer'", 3200, 
                   "Альбом BTS 'Love Yourself: Answer'", 
                   45, "BTS", colors["BTS"], 4.8, 456),
            Product(34, "BTS Official Light Stick", 5500, 
                   "Официальная светящаяся палочка BTS", 
                   30, "BTS", colors["BTS"], 4.9, 345),
            Product(35, "BTS BT21 Plush Keychain", 1800, 
                   "Брелок-игрушка BT21", 
                   80, "BTS", colors["BTS"], 4.8, 789),
            
            # Церковь
            Product(36, "Библия (Синодальный перевод)", 1500, 
                   "Священное Писание в твердом переплете", 
                   100, "Церковь", colors["Церковь"], 4.9, 234),
            Product(37, "Нательный крест серебряный", 2500, 
                   "Серебряный нательный крест 925 пробы", 
                   50, "Церковь", colors["Церковь"], 4.8, 178),
            Product(38, "Святая вода (освященная)", 300, 
                   "Освященная вода в пластиковой бутылке 0.5л", 
                   200, "Церковь", colors["Церковь"], 4.7, 456),
            Product(39, "Чеснок освященный (плетенка)", 200, 
                   "Освященный чеснок для защиты дома", 
                   150, "Церковь", colors["Церковь"], 4.6, 345),
            Product(40, "Кольцо 'Спаси и сохрани'", 3500, 
                   "Серебряное кольцо с гравировкой", 
                   40, "Церковь", colors["Церковь"], 4.8, 123),
            Product(41, "Икона 'Спаситель' (малая)", 1200, 
                   "Малая икона Иисуса Христа в рамке", 
                   80, "Церковь", colors["Церковь"], 4.9, 234),
            Product(42, "Ладан 'Иерусалимский'", 500, 
                   "Натуральный ладан для каждения", 
                   120, "Церковь", colors["Церковь"], 4.7, 89),
            Product(43, "Свечи восковые (набор 10 шт)", 400, 
                   "Натуральные восковые свечи", 
                   200, "Церковь", colors["Церковь"], 4.8, 567),
            Product(44, "Молитвослов", 600, 
                   "Сборник молитв на каждый день", 
                   90, "Церковь", colors["Церковь"], 4.8, 123),
            Product(45, "Псалтирь", 800, 
                   "Псалтирь на церковнославянском языке", 
                   70, "Церковь", colors["Церковь"], 4.7, 89),
            
            # Лучший - книги по программированию
            Product(46, "C# для профессионалов - М.А. Титов", 2500, 
                   "Полное руководство по C# с примерами и практическими заданиями. Автор: Титов М.А.", 
                   50, "Лучший", colors["Лучший"], 4.9, 567),
            Product(47, "Python: от новичка к эксперту - М.А. Титов", 2300, 
                   "Изучение Python с нуля до продвинутого уровня. Автор: Титов М.А.", 
                   45, "Лучший", colors["Лучший"], 4.8, 456),
            Product(48, "Java: полное руководство - М.А. Титов", 2700, 
                   "Все аспекты программирования на Java. Автор: Титов М.А.", 
                   40, "Лучший", colors["Лучший"], 4.8, 389),
            Product(49, "JavaScript: современный подход - М.А. Титов", 2200, 
                   "Современный JavaScript с ES6+ и фреймворками. Автор: Титов М.А.", 
                   55, "Лучший", colors["Лучший"], 4.7, 234),
            Product(50, "PHP и MySQL: разработка веб-приложений - М.А. Титов", 2400, 
                   "Создание динамических сайтов на PHP и MySQL. Автор: Титов М.А.", 
                   35, "Лучший", colors["Лучший"], 4.7, 178),
            Product(51, "Алгоритмы и структуры данных - М.А. Титов", 2800, 
                   "Фундаментальные алгоритмы и структуры данных. Автор: Титов М.А.", 
                   30, "Лучший", colors["Лучший"], 4.9, 456),
            Product(52, "React: разработка современных приложений - М.А. Титов", 2600, 
                   "Создание приложений на React с хуками и Redux. Автор: Титов М.А.", 
                   40, "Лучший", colors["Лучший"], 4.8, 345),
            Product(53, "Go: практическое руководство - М.А. Титов", 2900, 
                   "Разработка на Go с примерами и лучшими практиками. Автор: Титов М.А.", 
                   25, "Лучший", colors["Лучший"], 4.9, 234),
            Product(54, "Базы данных и SQL - М.А. Титов", 2100, 
                   "Проектирование баз данных и оптимизация запросов. Автор: Титов М.А.", 
                   60, "Лучший", colors["Лучший"], 4.8, 567),
            Product(55, "Архитектура программного обеспечения - М.А. Титов", 3200, 
                   "Проектирование и архитектура сложных систем. Автор: Титов М.А.", 
                   20, "Лучший", colors["Лучший"], 4.9, 123),
        ]
        
        return products_data
    
    def load_users(self):
        if os.path.exists('users.json'):
            try:
                with open('users.json', 'r', encoding='utf-8') as f:
                    users = json.load(f)
                    if isinstance(users, dict):
                        return users
                    else:
                        return {"admin": {"password": self.hash_password("admin123"), "role": "admin"}}
            except:
                return {"admin": {"password": self.hash_password("admin123"), "role": "admin"}}
        else:
            default_users = {"admin": {"password": self.hash_password("admin123"), "role": "admin"}}
            self.save_users(default_users)
            return default_users
    
    def save_users(self, users=None):
        if users is None:
            users = self.users
        try:
            with open('users.json', 'w', encoding='utf-8') as f:
                json.dump(users, f, indent=2, ensure_ascii=False)
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить пользователей: {str(e)}")
    
    def create_widgets(self):
        # Главный контейнер
        main_container = tk.Frame(self.root, bg="#f5f5f5")
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # Верхняя панель (как на WB)
        self.create_header(main_container)
        
        # Основной контент
        content_frame = tk.Frame(main_container, bg="#f5f5f5")
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Левая часть - каталог
        self.left_frame = tk.Frame(content_frame, bg="#f5f5f5")
        self.left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Правая часть - корзина
        self.right_frame = tk.Frame(content_frame, bg="white", width=380, relief=tk.FLAT, borderwidth=1)
        self.right_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))
        self.right_frame.pack_propagate(False)
        
        # Фильтры
        self.create_filters()
        
        # Область товаров
        self.create_products_area()
        
        # Корзина
        self.create_cart_panel()
    
    def create_header(self, parent):
        """Создает верхнюю панель как на WB"""
        header = tk.Frame(parent, bg="#4d54b0", height=80)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        # Логотип
        logo_frame = tk.Frame(header, bg="#4d54b0")
        logo_frame.pack(side=tk.LEFT, padx=30, pady=15)
        
        logo = tk.Label(logo_frame, text="🛍️ MagaZina", font=("Arial", 24, "bold"), 
                       fg="white", bg="#4d54b0")
        logo.pack()
        
        # Поисковая строка
        search_frame = tk.Frame(header, bg="#4d54b0")
        search_frame.pack(side=tk.LEFT, padx=50, fill=tk.X, expand=True)
        
        self.search_entry = tk.Entry(search_frame, font=("Arial", 12), bg="white", 
                                     relief=tk.FLAT, borderwidth=0)
        self.search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=10)
        self.search_entry.bind('<KeyRelease>', self.search_products)
        
        search_btn = tk.Button(search_frame, text="🔍 Найти", font=("Arial", 10, "bold"),
                              bg="white", fg="#4d54b0", relief=tk.FLAT, borderwidth=1,
                              command=lambda: self.search_products())
        search_btn.pack(side=tk.RIGHT, padx=5)
        
        # Правая панель с иконками
        icons_frame = tk.Frame(header, bg="#4d54b0")
        icons_frame.pack(side=tk.RIGHT, padx=20)
        
        # Кнопка "Войти" вместо иконки человечка
        self.login_header_btn = tk.Button(icons_frame, text="Войти", font=("Arial", 11, "bold"),
                                         bg="white", fg="#4d54b0", relief=tk.RAISED,
                                         command=self.show_login_dialog)
        self.login_header_btn.pack(side=tk.LEFT, padx=10)
        
        self.user_name_label = tk.Label(icons_frame, text="", font=("Arial", 10),
                                       bg="#4d54b0", fg="white")
        self.user_name_label.pack(side=tk.LEFT, padx=5)
        
        # Кнопка регистрации в хедере
        self.register_header_btn = tk.Button(icons_frame, text="Регистрация", font=("Arial", 10),
                                            bg="#6d74cd", fg="white", relief=tk.FLAT,
                                            command=self.show_register_dialog)
        self.register_header_btn.pack(side=tk.LEFT, padx=10)
        
        # Кнопка выхода
        self.logout_btn = tk.Button(icons_frame, text="Выйти", font=("Arial", 10),
                                   bg="#6d74cd", fg="white", relief=tk.FLAT,
                                   command=self.logout)
        self.logout_btn.pack(side=tk.LEFT, padx=10)
        self.logout_btn.pack_forget()  # Скрываем до входа
        
        # Скрываем кнопку входа после авторизации
        self.login_header_btn_default = self.login_header_btn
    
    def create_filters(self):
        """Создает панель фильтров"""
        filter_frame = tk.Frame(self.left_frame, bg="white", relief=tk.FLAT, borderwidth=1)
        filter_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Категории
        categories_frame = tk.Frame(filter_frame, bg="white")
        categories_frame.pack(fill=tk.X, padx=15, pady=10)
        
        tk.Label(categories_frame, text="Категории:", font=("Arial", 11, "bold"),
                bg="white").pack(anchor=tk.W)
        
        self.category_var = tk.StringVar(value="Все")
        categories = ["Все"] + sorted(list(set(p.category for p in self.products)))
        
        cats_frame = tk.Frame(categories_frame, bg="white")
        cats_frame.pack(fill=tk.X, pady=5)
        
        row = 0
        col = 0
        for cat in categories:
            rb = tk.Radiobutton(cats_frame, text=cat, variable=self.category_var, value=cat,
                               bg="white", command=self.filter_by_category)
            rb.grid(row=row, column=col, sticky=tk.W, padx=10, pady=2)
            col += 1
            if col >= 3:
                col = 0
                row += 1
        
        # Сортировка
        sort_frame = tk.Frame(filter_frame, bg="white")
        sort_frame.pack(fill=tk.X, padx=15, pady=10)
        
        tk.Label(sort_frame, text="Сортировка:", font=("Arial", 11, "bold"),
                bg="white").pack(anchor=tk.W)
        
        self.sort_var = tk.StringVar(value="По умолчанию")
        sort_options = ["По умолчанию", "По цене (возр.)", "По цене (убыв.)", "По названию", "По рейтингу"]
        
        sort_combo = ttk.Combobox(sort_frame, textvariable=self.sort_var, values=sort_options,
                                 state="readonly", width=25)
        sort_combo.pack(pady=5)
        sort_combo.bind('<<ComboboxSelected>>', self.sort_products)
    
    def create_products_area(self):
        """Создает область для товаров"""
        canvas_frame = tk.Frame(self.left_frame, bg="#f5f5f5")
        canvas_frame.pack(fill=tk.BOTH, expand=True)
        
        self.products_canvas = tk.Canvas(canvas_frame, bg="#f5f5f5", highlightthickness=0)
        scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=self.products_canvas.yview)
        self.products_scrollable = tk.Frame(self.products_canvas, bg="#f5f5f5")
        
        self.products_scrollable.bind(
            "<Configure>",
            lambda e: self.products_canvas.configure(scrollregion=self.products_canvas.bbox("all"))
        )
        
        self.products_canvas.create_window((0, 0), window=self.products_scrollable, anchor="nw")
        self.products_canvas.configure(yscrollcommand=scrollbar.set)
        
        self.products_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        def on_mousewheel(event):
            self.products_canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        self.products_canvas.bind("<MouseWheel>", on_mousewheel)
    
    def create_cart_panel(self):
        """Создает панель корзины как на WB"""
        # Заголовок корзины
        cart_header = tk.Frame(self.right_frame, bg="#f5f5f5", height=60)
        cart_header.pack(fill=tk.X)
        cart_header.pack_propagate(False)
        
        tk.Label(cart_header, text="Корзина", font=("Arial", 18, "bold"),
                bg="#f5f5f5").pack(side=tk.LEFT, padx=15, pady=15)
        
        self.cart_count_label = tk.Label(cart_header, text="0 товаров", font=("Arial", 11),
                                        bg="#f5f5f5", fg="#999999")
        self.cart_count_label.pack(side=tk.LEFT, padx=5, pady=15)
        
        # Область товаров в корзине
        cart_list_frame = tk.Frame(self.right_frame, bg="white")
        cart_list_frame.pack(fill=tk.BOTH, expand=True)
        
        self.cart_canvas = tk.Canvas(cart_list_frame, bg="white", highlightthickness=0)
        cart_scrollbar = ttk.Scrollbar(cart_list_frame, orient="vertical", command=self.cart_canvas.yview)
        self.cart_items_frame = tk.Frame(self.cart_canvas, bg="white")
        
        self.cart_items_frame.bind(
            "<Configure>",
            lambda e: self.cart_canvas.configure(scrollregion=self.cart_canvas.bbox("all"))
        )
        
        self.cart_canvas.create_window((0, 0), window=self.cart_items_frame, anchor="nw")
        self.cart_canvas.configure(yscrollcommand=cart_scrollbar.set)
        
        self.cart_canvas.pack(side="left", fill="both", expand=True)
        cart_scrollbar.pack(side="right", fill="y")
        
        # Нижняя панель с итогом
        bottom_frame = tk.Frame(self.right_frame, bg="white", relief=tk.RAISED, borderwidth=1)
        bottom_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        tk.Label(bottom_frame, text="Итого:", font=("Arial", 14, "bold"),
                bg="white").pack(anchor=tk.W, padx=15, pady=(15, 5))
        
        self.total_price_label = tk.Label(bottom_frame, text="0 ₽", font=("Arial", 20, "bold"),
                                         fg="#6d74cd", bg="white")
        self.total_price_label.pack(anchor=tk.W, padx=15, pady=(0, 10))
        
        # Кнопка заказа
        self.order_btn = tk.Button(bottom_frame, text="Заказать", font=("Arial", 14, "bold"),
                                  bg="#6d74cd", fg="white", command=self.show_payment_dialog,
                                  relief=tk.FLAT, height=2)
        self.order_btn.pack(fill=tk.X, padx=15, pady=10)
        
        def on_cart_mousewheel(event):
            self.cart_canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        self.cart_canvas.bind("<MouseWheel>", on_cart_mousewheel)
    
    def display_products(self, search_text="", category="Все"):
        for widget in self.products_scrollable.winfo_children():
            widget.destroy()
        
        filtered_products = self.products.copy()
        
        if search_text:
            filtered_products = [p for p in filtered_products if search_text.lower() in p.name.lower()]
        
        if category != "Все":
            filtered_products = [p for p in filtered_products if p.category == category]
        
        sort_type = self.sort_var.get()
        if sort_type == "По цене (возр.)":
            filtered_products.sort(key=lambda x: x.price)
        elif sort_type == "По цене (убыв.)":
            filtered_products.sort(key=lambda x: x.price, reverse=True)
        elif sort_type == "По названию":
            filtered_products.sort(key=lambda x: x.name)
        elif sort_type == "По рейтингу":
            filtered_products.sort(key=lambda x: x.rating, reverse=True)
        
        # Отображение товаров сеткой
        row = 0
        col = 0
        products_per_row = 3
        
        for product in filtered_products:
            # Карточка товара как на WB
            card = tk.Frame(self.products_scrollable, bg="white", relief=tk.RAISED, borderwidth=1)
            card.grid(row=row, column=col, padx=8, pady=8, sticky="nsew")
            
            # Изображение товара
            img_frame = tk.Frame(card, bg=product.color, width=200, height=200)
            img_frame.pack(pady=10, padx=10)
            img_frame.pack_propagate(False)
            
            icon = tk.Label(img_frame, text=self.get_category_icon(product.category),
                           font=("Arial", 60), bg=product.color, fg="white")
            icon.pack(expand=True)
            
            # Информация о товаре
            info_frame = tk.Frame(card, bg="white")
            info_frame.pack(fill=tk.X, padx=10, pady=5)
            
            # Рейтинг
            rating_frame = tk.Frame(info_frame, bg="white")
            rating_frame.pack(anchor=tk.W)
            
            stars = "★" * int(product.rating) + "☆" * (5 - int(product.rating))
            tk.Label(rating_frame, text=stars, font=("Arial", 10),
                    fg="#ffa200", bg="white").pack(side=tk.LEFT)
            tk.Label(rating_frame, text=f" {product.rating} • {product.reviews} отзывов",
                    font=("Arial", 9), fg="#999999", bg="white").pack(side=tk.LEFT)
            
            # Название
            name_label = tk.Label(info_frame, text=product.name, font=("Arial", 11, "bold"),
                                 wraplength=200, justify=tk.LEFT, bg="white")
            name_label.pack(anchor=tk.W, pady=5)
            
            # Цена
            price_label = tk.Label(info_frame, text=f"{product.price:,} ₽".replace(',', ' '),
                                  font=("Arial", 16, "bold"), fg="#6d74cd", bg="white")
            price_label.pack(anchor=tk.W, pady=2)
            
            # Наличие
            if product.stock > 0:
                stock_text = "В наличии" if product.stock > 10 else f"Осталось {product.stock} шт."
                stock_color = "green" if product.stock > 10 else "orange"
                tk.Label(info_frame, text=stock_text, font=("Arial", 9),
                        fg=stock_color, bg="white").pack(anchor=tk.W)
            
            # Кнопка "В корзину"
            btn_frame = tk.Frame(card, bg="white")
            btn_frame.pack(fill=tk.X, padx=10, pady=10)
            
            quantity_var = tk.IntVar(value=1)
            
            # Создаем функцию для добавления с текущим значением количества
            def make_add_command(p, q_var):
                return lambda: self.add_to_cart(p, q_var.get())
            
            if product.stock > 1:
                q_frame = tk.Frame(btn_frame, bg="white")
                q_frame.pack(side=tk.LEFT)
                
                def make_minus_command(var, max_val):
                    return lambda: self.update_quantity_spinner(var, -1, max_val)
                
                def make_plus_command(var, max_val):
                    return lambda: self.update_quantity_spinner(var, 1, max_val)
                
                tk.Button(q_frame, text="-", width=2, 
                         command=make_minus_command(quantity_var, product.stock),
                         relief=tk.RAISED).pack(side=tk.LEFT)
                quantity_entry = tk.Entry(q_frame, textvariable=quantity_var, width=5, justify=tk.CENTER)
                quantity_entry.pack(side=tk.LEFT, padx=2)
                tk.Button(q_frame, text="+", width=2,
                         command=make_plus_command(quantity_var, product.stock),
                         relief=tk.RAISED).pack(side=tk.LEFT)
            
            add_btn = tk.Button(btn_frame, text="В корзину", font=("Arial", 10),
                               bg="#6d74cd", fg="white", relief=tk.FLAT,
                               command=make_add_command(product, quantity_var))
            add_btn.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=5)
            
            col += 1
            if col >= products_per_row:
                col = 0
                row += 1
        
        for i in range(products_per_row):
            self.products_scrollable.grid_columnconfigure(i, weight=1)
    
    def update_quantity_spinner(self, var, delta, max_val):
        new_val = var.get() + delta
        if 1 <= new_val <= max_val:
            var.set(new_val)
    
    def get_category_icon(self, category):
        icons = {
            "Электроника": "💻",
            "Аудио": "🎧",
            "Комплектующие": "     ⌨️",
            "Накопители": "💾",
            "Аксессуары": "⌚",
            "Сетевое": "📡",
            "Офис": "📎",
            "BTS": "💜",
            "Церковь": "⛪",
            "Лучший": "📚"
        }
        return icons.get(category, "📦")
    
    def update_cart_display(self):
        for widget in self.cart_items_frame.winfo_children():
            widget.destroy()
        
        if not self.cart.items:
            empty_frame = tk.Frame(self.cart_items_frame, bg="white", height=300)
            empty_frame.pack(fill=tk.BOTH, expand=True)
            tk.Label(empty_frame, text="🛒\n\nВ корзине пока пусто", font=("Arial", 14),
                    fg="#999999", bg="white", justify=tk.CENTER).pack(expand=True)
        else:
            for item in self.cart.items:
                product = item['product']
                quantity = item['quantity']
                total = product.price * quantity
                
                item_frame = tk.Frame(self.cart_items_frame, bg="white", relief=tk.GROOVE, borderwidth=1)
                item_frame.pack(fill=tk.X, padx=10, pady=5)
                
                # Название
                name_label = tk.Label(item_frame, text=product.name, font=("Arial", 10, "bold"),
                                     wraplength=250, justify=tk.LEFT, bg="white")
                name_label.pack(anchor=tk.W, padx=10, pady=(10, 5))
                
                # Цена и количество
                info_frame = tk.Frame(item_frame, bg="white")
                info_frame.pack(fill=tk.X, padx=10, pady=5)
                
                price_label = tk.Label(info_frame, text=f"{product.price:,} ₽".replace(',', ' '),
                                      font=("Arial", 11, "bold"), fg="#6d74cd", bg="white")
                price_label.pack(side=tk.LEFT)
                
                # Кнопки количества
                q_frame = tk.Frame(info_frame, bg="white")
                q_frame.pack(side=tk.RIGHT)
                
                def make_decrease(p_id, current_q, prod):
                    def decrease():
                        if current_q > 1:
                            new_q = current_q - 1
                            for cart_item in self.cart.items:
                                if cart_item['product'].id == p_id:
                                    cart_item['quantity'] = new_q
                                    break
                            self.update_cart_display()
                    return decrease
                
                def make_increase(p_id, current_q, prod):
                    def increase():
                        if current_q < prod.stock:
                            new_q = current_q + 1
                            for cart_item in self.cart.items:
                                if cart_item['product'].id == p_id:
                                    cart_item['quantity'] = new_q
                                    break
                            self.update_cart_display()
                    return increase
                
                def make_remove(p_id):
                    def remove_item():
                        self.remove_from_cart_by_id(p_id)
                    return remove_item
                
                tk.Button(q_frame, text="-", width=2,
                         command=make_decrease(product.id, quantity, product)).pack(side=tk.LEFT)
                tk.Label(q_frame, text=str(quantity), width=5, relief=tk.SUNKEN,
                        bg="white").pack(side=tk.LEFT, padx=2)
                tk.Button(q_frame, text="+", width=2,
                         command=make_increase(product.id, quantity, product)).pack(side=tk.LEFT)
                
                # Сумма
                total_label = tk.Label(item_frame, text=f"Итого: {total:,} ₽".replace(',', ' '),
                                      font=("Arial", 10, "bold"), fg="#6d74cd", bg="white")
                total_label.pack(anchor=tk.E, padx=10, pady=5)
                
                # Кнопка удаления
                remove_btn = tk.Button(item_frame, text="Удалить", fg="#999999", bg="white",
                                      relief=tk.FLAT, font=("Arial", 9),
                                      command=make_remove(product.id))
                remove_btn.pack(anchor=tk.E, padx=10, pady=(0, 10))
        
        total = self.cart.get_total()
        self.total_price_label.config(text=f"{total:,} ₽".replace(',', ' '))
        
        items_count = self.cart.get_items_count()
        self.cart_count_label.config(text=f"{items_count} товаров")
        
        if items_count == 0:
            self.order_btn.config(state=tk.DISABLED, bg="#cccccc")
        else:
            self.order_btn.config(state=tk.NORMAL, bg="#6d74cd")
    
    def remove_from_cart_by_id(self, product_id):
        self.cart.items = [item for item in self.cart.items if item['product'].id != product_id]
        self.update_cart_display()
    
    def search_products(self, event=None):
        self.display_products(self.search_entry.get(), self.category_var.get())
    
    def filter_by_category(self):
        self.display_products(self.search_entry.get(), self.category_var.get())
    
    def sort_products(self, event=None):
        self.display_products(self.search_entry.get(), self.category_var.get())
    
    def add_to_cart(self, product, quantity):
        if quantity > product.stock:
            messagebox.showerror("Ошибка", f"Недостаточно товара. Доступно: {product.stock} шт.")
            return
        
        current_quantity = 0
        for item in self.cart.items:
            if item['product'].id == product.id:
                current_quantity = item['quantity']
                break
        
        if current_quantity + quantity > product.stock:
            messagebox.showerror("Ошибка", f"Товара нет на складе {product.stock - current_quantity} шт.")
            return
        
        self.cart.add_item(product, quantity)
        self.update_cart_display()
        
        messagebox.showinfo("Успех", f"Товар добавлен в корзину")
    
    def show_payment_dialog(self):
        if self.cart.get_items_count() == 0:
            messagebox.showwarning("Предупреждение", "Корзина пуста")
            return
        
        if not self.current_user:
            result = messagebox.askyesno("Требуется авторизация",
                                        "Для оформления заказа необходимо войти.\nВойти сейчас?")
            if result:
                self.show_login_dialog()
            return
        
        # Диалог оформления заказа
        dialog = tk.Toplevel(self.root)
        dialog.title("Оформление заказа")
        dialog.geometry("600x700")
        dialog.configure(bg="#f5f5f5")
        dialog.transient(self.root)
        dialog.grab_set()
        
        main_frame = tk.Frame(dialog, bg="#f5f5f5")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Заголовок
        tk.Label(main_frame, text="Оформление заказа", font=("Arial", 20, "bold"),
                bg="#f5f5f5").pack(anchor=tk.W, pady=(0, 20))
        
        # Секция 1: Товары
        goods_frame = tk.LabelFrame(main_frame, text="Товары", font=("Arial", 12, "bold"),
                                   bg="white", fg="#6d74cd")
        goods_frame.pack(fill=tk.X, pady=10)
        
        for item in self.cart.items:
            item_frame = tk.Frame(goods_frame, bg="white")
            item_frame.pack(fill=tk.X, padx=10, pady=5)
            
            tk.Label(item_frame, text=f"{item['product'].name}", font=("Arial", 10),
                    bg="white").pack(side=tk.LEFT)
            tk.Label(item_frame, text=f"{item['quantity']} шт", font=("Arial", 10),
                    bg="white", fg="#666666").pack(side=tk.RIGHT, padx=10)
            tk.Label(item_frame, text=f"{item['product'].price * item['quantity']:,} ₽".replace(',', ' '),
                    font=("Arial", 10, "bold"), fg="#6d74cd", bg="white").pack(side=tk.RIGHT)
        
        # Секция 2: Способ получения
        delivery_frame = tk.LabelFrame(main_frame, text="Способ получения", font=("Arial", 12, "bold"),
                                      bg="white", fg="#6d74cd")
        delivery_frame.pack(fill=tk.X, pady=10)
        
        delivery_var = tk.StringVar(value="delivery")
        tk.Radiobutton(delivery_frame, text="Доставка", variable=delivery_var, value="delivery",
                      bg="white").pack(anchor=tk.W, padx=10, pady=5)
        tk.Radiobutton(delivery_frame, text="Пункт выдачи", variable=delivery_var, value="pickup",
                      bg="white").pack(anchor=tk.W, padx=10, pady=5)
        
        # Секция 3: Адрес
        address_frame = tk.LabelFrame(main_frame, text="Адрес доставки", font=("Arial", 12, "bold"),
                                     bg="white", fg="#6d74cd")
        address_frame.pack(fill=tk.X, pady=10)
        
        address_entry = tk.Text(address_frame, height=3, width=50, font=("Arial", 10))
        address_entry.pack(padx=10, pady=10, fill=tk.X)
        
        # Секция 4: Способ оплаты
        payment_frame = tk.LabelFrame(main_frame, text="Способ оплаты", font=("Arial", 12, "bold"),
                                     bg="white", fg="#6d74cd")
        payment_frame.pack(fill=tk.X, pady=10)
        
        payment_var = tk.StringVar(value="card")
        payment_options = [
            ("💳 Банковская карта", "card"),
            ("📱 СБП", "sbp"),
            ("💰 Наличные при получении", "cash"),
            ("🏦 Яндекс.Касса", "yandex"),
        ]
        
        for text, value in payment_options:
            tk.Radiobutton(payment_frame, text=text, variable=payment_var, value=value,
                          bg="white").pack(anchor=tk.W, padx=10, pady=3)
        
        # Итого
        total_frame = tk.Frame(main_frame, bg="white", relief=tk.RAISED, borderwidth=1)
        total_frame.pack(fill=tk.X, pady=10)
        
        total = self.cart.get_total()
        tk.Label(total_frame, text="Итого к оплате:", font=("Arial", 14, "bold"),
                bg="white").pack(side=tk.LEFT, padx=15, pady=15)
        tk.Label(total_frame, text=f"{total:,} ₽".replace(',', ' '), font=("Arial", 18, "bold"),
                fg="#6d74cd", bg="white").pack(side=tk.RIGHT, padx=15, pady=15)
        
        # Кнопка оформления
        def confirm_order():
            address = address_entry.get("1.0", tk.END).strip()
            if not address and delivery_var.get() == "delivery":
                messagebox.showerror("Ошибка", "Введите адрес доставки")
                return
            
            order_id = len(self.get_orders()) + 1
            order = {
                "order_id": order_id,
                "user": self.current_user,
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "total": total,
                "payment_method": payment_var.get(),
                "delivery_method": delivery_var.get(),
                "address": address if delivery_var.get() == "delivery" else "Пункт выдачи",
                "status": "Оформлен",
                "items": [
                    {
                        "name": item['product'].name,
                        "quantity": item['quantity'],
                        "price": item['product'].price,
                        "total": item['product'].price * item['quantity']
                    }
                    for item in self.cart.items
                ]
            }
            
            orders = self.get_orders()
            orders.append(order)
            self.save_orders(orders)
            
            self.cart.clear()
            self.update_cart_display()
            
            messagebox.showinfo("Заказ оформлен",
                               f"✅ Заказ №{order_id} успешно оформлен!\n"
                               f"💰 Сумма: {total:,} ₽\n"
                               f"Спасибо за покупку!".replace(',', ' '))
            dialog.destroy()
        
        tk.Button(main_frame, text="Оформить заказ", font=("Arial", 14, "bold"),
                 bg="#6d74cd", fg="white", command=confirm_order, relief=tk.FLAT,
                 height=2).pack(fill=tk.X, pady=10)
    
    def get_orders(self):
        if os.path.exists('orders.json'):
            try:
                with open('orders.json', 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def save_orders(self, orders):
        try:
            with open('orders.json', 'w', encoding='utf-8') as f:
                json.dump(orders, f, indent=2, ensure_ascii=False)
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить заказ: {str(e)}")
    
    def show_login_dialog(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Вход в систему")
        dialog.geometry("400x400")
        dialog.configure(bg="#f5f5f5")
        dialog.transient(self.root)
        dialog.grab_set()
        
        main_frame = tk.Frame(dialog, bg="#f5f5f5")
        main_frame.pack(expand=True, padx=30, pady=30)
        
        tk.Label(main_frame, text="Вход в MagaZina", font=("Arial", 20, "bold"),
                bg="#f5f5f5").pack(pady=20)
        
        tk.Label(main_frame, text="Логин", bg="#f5f5f5").pack(anchor=tk.W)
        username_entry = tk.Entry(main_frame, font=("Arial", 11), width=30)
        username_entry.pack(pady=5, fill=tk.X)
        
        tk.Label(main_frame, text="Пароль", bg="#f5f5f5").pack(anchor=tk.W, pady=(10, 0))
        password_entry = tk.Entry(main_frame, show="*", font=("Arial", 11), width=30)
        password_entry.pack(pady=5, fill=tk.X)
        
        def login():
            username = username_entry.get()
            password = self.hash_password(password_entry.get())
            
            if username in self.users and self.users[username]["password"] == password:
                self.current_user = username
                # Меняем кнопку "Войти" на имя пользователя
                self.login_header_btn.pack_forget()
                self.user_name_label.config(text=username)
                self.user_name_label.pack(side=tk.LEFT, padx=5)
                # Показываем кнопку выхода, скрываем кнопку регистрации
                self.logout_btn.pack(side=tk.LEFT, padx=10)
                self.register_header_btn.pack_forget()
                dialog.destroy()
                messagebox.showinfo("Успех", f"Добро пожаловать, {username}!")
            else:
                messagebox.showerror("Ошибка", "Неверный логин или пароль")
        
        tk.Button(main_frame, text="Войти", font=("Arial", 12, "bold"),
                 bg="#6d74cd", fg="white", command=login, relief=tk.FLAT,
                 height=2).pack(fill=tk.X, pady=20)
        
        # Кнопка регистрации в диалоге
        tk.Button(main_frame, text="Нет аккаунта? Зарегистрироваться", font=("Arial", 10),
                 bg="white", fg="#c957b6", command=lambda: [dialog.destroy(), self.show_register_dialog()],
                 relief=tk.FLAT).pack(pady=10)
        
        tk.Label(main_frame, text="Тестовый аккаунт: admin / admin123",
                font=("Arial", 9), fg="#999999", bg="#f5f5f5").pack()
    
    def show_register_dialog(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Регистрация")
        dialog.geometry("400x450")
        dialog.configure(bg="#f5f5f5")
        dialog.transient(self.root)
        dialog.grab_set()
        
        main_frame = tk.Frame(dialog, bg="#f5f5f5")
        main_frame.pack(expand=True, padx=30, pady=30)
        
        tk.Label(main_frame, text="Регистрация", font=("Arial", 20, "bold"),
                bg="#f5f5f5").pack(pady=20)
        
        tk.Label(main_frame, text="Логин", bg="#f5f5f5").pack(anchor=tk.W)
        username_entry = tk.Entry(main_frame, font=("Arial", 11), width=30)
        username_entry.pack(pady=5, fill=tk.X)
        
        tk.Label(main_frame, text="Пароль", bg="#f5f5f5").pack(anchor=tk.W, pady=(10, 0))
        password_entry = tk.Entry(main_frame, show="*", font=("Arial", 11), width=30)
        password_entry.pack(pady=5, fill=tk.X)
        
        tk.Label(main_frame, text="Подтверждение пароля", bg="#f5f5f5").pack(anchor=tk.W, pady=(10, 0))
        confirm_entry = tk.Entry(main_frame, show="*", font=("Arial", 11), width=30)
        confirm_entry.pack(pady=5, fill=tk.X)
        
        def register():
            username = username_entry.get().strip()
            password = password_entry.get()
            confirm = confirm_entry.get()
            
            if not username or not password:
                messagebox.showerror("Ошибка", "Заполните все поля")
                return
            
            if password != confirm:
                messagebox.showerror("Ошибка", "Пароли не совпадают")
                return
            
            if username in self.users:
                messagebox.showerror("Ошибка", "Пользователь уже существует")
                return
            
            self.users[username] = {"password": self.hash_password(password), "role": "user"}
            self.save_users()
            messagebox.showinfo("Успех", "Регистрация успешна! Теперь вы можете войти.")
            dialog.destroy()
            self.show_login_dialog()
        
        tk.Button(main_frame, text="Зарегистрироваться", font=("Arial", 12, "bold"),
                 bg="#6d74cd", fg="white", command=register, relief=tk.FLAT,
                 height=2).pack(fill=tk.X, pady=20)
        
        tk.Button(main_frame, text="Уже есть аккаунт? Войти", font=("Arial", 10),
                 bg="white", fg="#6d74cd", command=lambda: [dialog.destroy(), self.show_login_dialog()],
                 relief=tk.FLAT).pack(pady=10)
    
    def logout(self):
        self.current_user = None
        self.user_name_label.config(text="")
        self.user_name_label.pack_forget()
        # Показываем кнопку "Войти" обратно
        self.login_header_btn.pack(side=tk.LEFT, padx=10)
        self.logout_btn.pack_forget()
        self.register_header_btn.pack(side=tk.LEFT, padx=10)
        
        # Очищаем корзину при выходе
        self.cart.clear()
        self.update_cart_display()
        
        messagebox.showinfo("Информация", "Вы вышли из системы")

def main():
    root = tk.Tk()
    app = OnlineStore(root)
    root.mainloop()

if __name__ == "__main__":
    main()