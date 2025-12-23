import tkinter as tk

from models import ContadorModel
from views import ContadorView
from controllers import ContadorController


def main():
    root = tk.Tk()
    root.title("Exemplo MVC com Tkinter")

    view = ContadorView(root)
    view.pack(padx=20, pady=20)

    model = ContadorModel()

    controller = ContadorController(view, model)

    root.mainloop()


if __name__ == "__main__":
    main()
