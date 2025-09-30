import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class LoginWindow(tk.Toplevel):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.title("Login")
        self.geometry("300x150")

        self.username_label = ttk.Label(self, text="Usuário:")
        self.username_label.pack(pady=5)
        self.username_entry = ttk.Entry(self)
        self.username_entry.pack(pady=5)

        self.password_label = ttk.Label(self, text="Senha:")
        self.password_label.pack(pady=5)
        self.password_entry = ttk.Entry(self, show="*")
        self.password_entry.pack(pady=5)
        
        self.login_button = tk.Button(self, text="Login", command=self.login)
        self.login_button.pack(pady=10)
        
        self.grab_set()

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        self.controller.handle_login(username, password)

class MainWindow(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        self.create_widgets()

    def create_widgets(self):
        frame_form = ttk.Frame(self)
        frame_form.pack(pady=10)

        ttk.Label(frame_form, text="Nome:").grid(row=0, column=0, padx=5, pady=5)
        self.name_entry = ttk.Entry(frame_form)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frame_form, text="Preço:").grid(row=1, column=0, padx=5, pady=5)
        self.price_entry = ttk.Entry(frame_form)
        self.price_entry.grid(row=1, column=1, padx=5, pady=5)

        frame_buttons = ttk.Frame(self)
        frame_buttons.pack(pady=10)

        ttk.Button(frame_buttons, text="Adicionar", command=self.add_product).pack(side=tk.LEFT, padx=5)
        ttk.Button(frame_buttons, text="Atualizar", command=self.update_product).pack(side=tk.LEFT, padx=5)
        ttk.Button(frame_buttons, text="Deletar", command=self.delete_product).pack(side=tk.LEFT, padx=5)
        ttk.Button(frame_buttons, text="Gráfico de Preços", command=self.show_graph).pack(side=tk.LEFT, padx=5)

        columns = ("id", "name", "price")
        self.tree = ttk.Treeview(self, columns=columns, show="headings")
        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Nome")
        self.tree.heading("price", text="Preço")
        self.tree.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

        self.tree.bind("<<TreeviewSelect>>", self.on_item_select)
        
        self.load_products()

    def load_products(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        products = self.controller.get_products()
        for product in products:
            self.tree.insert("", tk.END, values=product)

    def on_item_select(self, event):
        selected_item = self.tree.selection()
        if selected_item:
            item = self.tree.item(selected_item)
            values = item['values']
            self.name_entry.delete(0, tk.END)
            self.name_entry.insert(0, values[1])
            self.price_entry.delete(0, tk.END)
            self.price_entry.insert(0, values[2])

    def add_product(self):
        name = self.name_entry.get()
        price = self.price_entry.get()
        if name and price:
            self.controller.add_product(name, price)
            self.load_products()
            self.clear_entries()
        else:
            messagebox.showwarning("Aviso", "Todos os campos são obrigatórios.")

    def update_product(self):
        selected_item = self.tree.selection()
        if selected_item:
            item_id = self.tree.item(selected_item)['values'][0]
            name = self.name_entry.get()
            price = self.price_entry.get()
            if name and price:
                self.controller.update_product(item_id, name, price)
                self.load_products()
                self.clear_entries()
            else:
                messagebox.showwarning("Aviso", "Todos os campos são obrigatórios.")
        else:
            messagebox.showwarning("Aviso", "Selecione um produto para atualizar.")

    def delete_product(self):
        selected_item = self.tree.selection()
        if selected_item:
            item_id = self.tree.item(selected_item)['values'][0]
            self.controller.delete_product(item_id)
            self.load_products()
            self.clear_entries()
        else:
            messagebox.showwarning("Aviso", "Selecione um produto para deletar.")
            
    def clear_entries(self):
        self.name_entry.delete(0, tk.END)
        self.price_entry.delete(0, tk.END)
        self.tree.selection_remove(self.tree.selection())

    def show_graph(self):
        products = self.controller.get_products()
        if not products:
            messagebox.showinfo("Informação", "Não há produtos para gerar o gráfico.")
            return

        graph_window = tk.Toplevel(self)
        graph_window.title("Gráfico de Preços por Produto")
        
        names = [p[1] for p in products]
        prices = [float(p[2]) for p in products]
        
        fig = Figure(figsize=(8, 5), dpi=100)
        plot = fig.add_subplot(1, 1, 1)
        plot.bar(names, prices)
        plot.set_title("Preços por Produto")
        plot.set_xlabel("Produto")
        plot.set_ylabel("Preço (R$)")

        canvas = FigureCanvasTkAgg(fig, master=graph_window)
        canvas.draw()
        canvas.get_tk_widget().pack()