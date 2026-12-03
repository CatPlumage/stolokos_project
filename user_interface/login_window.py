# login_window.py
import os
import sys
from PyQt6 import QtWidgets, QtCore
from ui.ui_login import Ui_LoginWindow
from crud.users import get_user_by_login

class LoginWindow(QtWidgets.QMainWindow):
    def __init__(self, parent_app=None):
        super().__init__()
        self.ui = Ui_LoginWindow()
        self.ui.setupUi(self)
        self.setFixedSize(self.size())
        self.parent_app = parent_app
        self.ui.btn_login.clicked.connect(self.handle_login)
        self.ui.btn_guest.clicked.connect(self.handle_guest)

    def handle_login(self):
        login = self.ui.input_login.text().strip()
        password = self.ui.input_password.text().strip()
        if not login or not password:
            QtWidgets.QMessageBox.warning(self, "Предупреждение", "Введите логин и пароль для входа в систему")
            return
        try:
            user = get_user_by_login(login)
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Ошибка подключения к БД", f"Не удалось подключиться к БД. Проверьте файл .env (образец в .env.example).\n\nДетали: {e}")
            return
        if user is None:
            QtWidgets.QMessageBox.warning(self, "Предупреждение", "Пользователь не найден")
            return
        if user.password != password:
            QtWidgets.QMessageBox.warning(self, "Предупреждение", "Неверный пароль")
            return
        self.open_products_window(user)

    def handle_guest(self):
        self.open_products_window(None)

    def open_products_window(self, user):
        from user_interface.products_window import ProductsWindow
        
        # Создаем окно товаров
        self.products_window = ProductsWindow(user=user, parent_login=self)
        self.products_window.show()
        
        # Скрываем окно входа
        self.hide()