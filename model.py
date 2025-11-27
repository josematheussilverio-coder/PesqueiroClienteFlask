class Cliente:
    def __init__(self, nome, telefone, data_nascimento, id = None):
        self.nome = nome
        self.telefone = telefone
        self.data_nascimento = data_nascimento
        self.id = id

    def __str__(self):
        return Cliente