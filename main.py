from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.screenmanager import MDScreenManager
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDRaisedButton, MDFloatingActionButton
from kivymd.uix.label import MDLabel
from kivymd.uix.card import MDCard
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.fitimage import FitImage
from kivy.metrics import dp
import os

cart = []

# ---------------- ترجمة النصوص ----------------
translations = {
    "en": {
        "welcome": "Welcome To My Restaurant 🍽",
        "view_menu": "View Menu",
        "our_branches": "Our Branches",
        "add_to_cart": "Add to Cart",
        "cart": "🛒 Your Cart",
        "cart_empty": "Cart is empty",
        "total_items": "Total Items",
        "total_price": "Total Price",
        "order_now": "Order Now",
        "back": "Back"
    },
    "ar": {
        "welcome": "مرحبا بك في مطعمي 🍽",
        "view_menu": "عرض القائمة",
        "our_branches": "فروعنا",
        "add_to_cart": "أضف للسلة",
        "cart": "🛒 سلتك",
        "cart_empty": "السلة فارغة",
        "total_items": "عدد الأصناف",
        "total_price": "السعر الإجمالي",
        "order_now": "اطلب الآن",
        "back": "عودة"
    }
}

# الوضع الافتراضي للغة
current_lang = "en"

# ---------------- WELCOME SCREEN ----------------
class WelcomeScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.layout = MDBoxLayout(
            orientation="vertical",
            spacing=30,
            padding=40,
            pos_hint={"center_y": 0.6}
        )
        self.title = MDLabel(halign="center", font_style="H4")
        self.menu_btn = MDRaisedButton(pos_hint={"center_x": 0.5})
        self.branch_btn = MDRaisedButton(pos_hint={"center_x": 0.5})
        self.lang_btn = MDRaisedButton(pos_hint={"center_x": 0.5})
        self.lang_btn.bind(on_press=self.toggle_language)
        self.menu_btn.bind(on_press=lambda x: setattr(self.manager, "current", "menu"))
        self.branch_btn.bind(on_press=lambda x: setattr(self.manager, "current", "branches"))

        self.layout.add_widget(self.title)
        self.layout.add_widget(self.menu_btn)
        self.layout.add_widget(self.branch_btn)
        self.layout.add_widget(self.lang_btn)
        self.add_widget(self.layout)
        self.update_texts()

    def toggle_language(self, instance):
        global current_lang
        current_lang = "ar" if current_lang == "en" else "en"
        for screen in self.manager.screens:
            if hasattr(screen, "update_texts"):
                screen.update_texts()

    def update_texts(self):
        self.title.text = translations[current_lang]["welcome"]
        self.menu_btn.text = translations[current_lang]["view_menu"]
        self.branch_btn.text = translations[current_lang]["our_branches"]
        self.lang_btn.text = "English / عربي"

# ---------------- MENU SCREEN ----------------
class MenuScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.main_layout = MDBoxLayout(orientation="vertical")
        self.scroll = MDScrollView()
        self.menu_layout = MDBoxLayout(
            orientation="vertical",
            spacing=dp(15),
            padding=dp(15),
            adaptive_height=True
        )

        current_dir = os.path.dirname(os.path.abspath(__file__))
        self.foods = [
            {"name": f"Food {i}", "price": f"{10+i}$", 
             "image": os.path.join(current_dir, "image", f"food{i}.png")}
            for i in range(1, 21)
        ]

        for food in self.foods:
            # لو الصورة مش موجودة استخدم صورة افتراضية
            if not os.path.exists(food["image"]):
                food["image"] = os.path.join(current_dir, "image", "default.png")

            card = MDCard(
                size_hint=(1, None),
                height=dp(140),
                radius=[20],
                elevation=6,
                padding=dp(10)
            )
            box = MDBoxLayout(orientation="horizontal", spacing=dp(10))
            image = FitImage(source=food["image"], size_hint=(0.4, 1), radius=[15])
            info = MDBoxLayout(orientation="vertical", spacing=dp(5))
            name = MDLabel(text=food["name"], font_style="H6")
            price = MDLabel(text=food["price"], theme_text_color="Primary")
            btn = MDRaisedButton(size_hint=(None, None), size=(dp(120), dp(40)))
            btn.bind(on_press=lambda x, item=food: self.add_to_cart(item))
            info.add_widget(name)
            info.add_widget(price)
            info.add_widget(btn)
            box.add_widget(image)
            box.add_widget(info)
            card.add_widget(box)
            self.menu_layout.add_widget(card)
            food["btn_widget"] = btn

        self.scroll.add_widget(self.menu_layout)
        self.main_layout.add_widget(self.scroll)
        self.add_widget(self.main_layout)

        self.fab = MDFloatingActionButton(icon="cart", pos_hint={"right": 0.95, "y": 0.05})
        self.fab.bind(on_press=lambda x: setattr(self.manager, "current", "cart"))
        self.add_widget(self.fab)

        self.update_texts()

    def add_to_cart(self, item):
        cart.append(item)
        print("Cart:", cart)

    def update_texts(self):
        for food in self.foods:
            food["btn_widget"].text = translations[current_lang]["add_to_cart"]

# ---------------- CART SCREEN ----------------
class CartScreen(MDScreen):
    def on_enter(self):
        super().on_enter()
        self.clear_widgets()
        layout = MDBoxLayout(orientation="vertical", padding=20, spacing=15)
        layout.add_widget(MDLabel(text=translations[current_lang]["cart"], halign="center", font_style="H4"))

        if not cart:
            layout.add_widget(MDLabel(text=translations[current_lang]["cart_empty"], halign="center"))
        else:
            total = 0
            for item in cart:
                name = item["name"]
                price = int(item["price"].replace("$", ""))
                total += price
                layout.add_widget(MDLabel(text=f"{name} - {price}$", halign="left"))
            layout.add_widget(MDLabel(text=f"{translations[current_lang]['total_items']}: {len(cart)}", halign="left"))
            layout.add_widget(MDLabel(text=f"{translations[current_lang]['total_price']}: {total}$", halign="left"))
            order_btn = MDRaisedButton(text=translations[current_lang]["order_now"], pos_hint={"center_x": 0.5})
            order_btn.bind(on_press=lambda x: self.send_order(total))
            layout.add_widget(order_btn)

        back_btn = MDRaisedButton(text=translations[current_lang]["back"], pos_hint={"center_x": 0.5})
        back_btn.bind(on_press=lambda x: setattr(self.manager, "current", "menu"))
        layout.add_widget(back_btn)
        self.add_widget(layout)

    def send_order(self, total):
        message = "New Order:\n"
        for item in cart:
            message += f"{item['name']} - {item['price']}\n"
        message += f"\nTotal: {total}$"
        print(message)

# ---------------- MAIN APP ----------------
class RestaurantApp(MDApp):
    def build(self):
        self.theme_cls.primary_palette = "Orange"
        self.theme_cls.theme_style = "Light"
        sm = MDScreenManager()
        sm.add_widget(WelcomeScreen(name="welcome"))
        sm.add_widget(MenuScreen(name="menu"))
        sm.add_widget(CartScreen(name="cart"))
        return sm

if __name__ == "__main__":
    RestaurantApp().run()
