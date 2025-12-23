class ContadorController:
    def __init__(self, view, model):
        self.view = view
        self.model = model

        # liga eventos da View aos métodos do Controller
        self.view.btn_incrementar.config(
            command=self.incrementar
        )

        self.view.btn_decrementar.config(
            command=self.decrementar
        )

        # valor inicial na tela
        self.atualizar_view()

    def incrementar(self):
        self.model.incrementar()
        self.atualizar_view()

    def decrementar(self):
        self.model.decrementar()
        self.atualizar_view()

    def atualizar_view(self):
        valor = self.model.obter_valor()
        self.view.lbl_valor.config(text=str(valor))
