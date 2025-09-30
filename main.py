import tkinter as tk
from tkinter import messagebox
from database import DatabaseManager
from gui import LoginWindow, MainWindow

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Gerenciamento de Produtos")
        self.geometry("800x600")
        self.withdraw() 
        
        self.db_manager = DatabaseManager(
            host="localhost",
            user="root",
            password="C27727caio?3007", 
            database="tkinter_trabalho"
        )
        
        self.show_login_window()

    def show_login_window(self):
        login = LoginWindow(self, self)
        login.protocol("WM_DELETE_WINDOW", self.quit)

    def handle_login(self, username, password):
        if self.db_manager.verify_user(username, password):
            self.deiconify() 
            self.login_success()
        else:
            messagebox.showerror("Erro de Login", "Usuário ou senha inválidos.")

    def login_success(self):
        for widget in self.winfo_children():
            if isinstance(widget, tk.Toplevel):
                widget.destroy()

        main_frame = MainWindow(self, self)
        main_frame.pack(fill=tk.BOTH, expand=True)

    def get_products(self):
        return self.db_manager.get_products()

    def add_product(self, name, price):
        self.db_manager.add_product(name, price)

    def update_product(self, product_id, name, price):
        self.db_manager.update_product(product_id, name, price)
        
    def delete_product(self, product_id):
        self.db_manager.delete_product(product_id)

if __name__ == "__main__":
    app = App()
    app.mainloop()