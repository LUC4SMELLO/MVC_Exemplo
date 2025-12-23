import tkinter as tk


class ContadorView(tk.Frame):
    def __init__(self, master):
        super().__init__(master)

        self.lbl_valor = tk.Label(self, text="0", font=("Arial", 20))

        self.btn_incrementar = tk.Button(self, text="+", width=5)
        self.btn_decrementar = tk.Button(self, text="-", width=5)

        self.lbl_valor.pack(pady=10)
        self.btn_incrementar.pack()
        self.btn_decrementar.pack()
