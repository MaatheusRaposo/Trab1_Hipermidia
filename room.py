from monstro import Monster

class Room:
    def __init__(self, name, description, connections, itens, monster, use):
        self.name = name
        self.description = description
        self.connections = connections 
        self.itens = itens or {}
        self.monster = Monster(**monster) if monster else None
        self.use = use or []

        

    def show_info(self):
        print(f"\n=== {self.name.upper()} ===")
        print(f"{self.description}")
        print(f"Saídas: {', '.join(self.connections.keys()) if self.connections else 'Nenhuma'}")
        print(f"Itens: {', '.join(self.itens.keys()) if self.itens else 'Nenhum'}")

        if self.use:
            print("Usos possíveis nesta sala:")
            for use in self.use:
                item = use["item"]
                print(f"Pode usar o item: {item}")


    def mov(self, player, direction, rooms):
        if direction not in self.connections:
            print("Direcao invalida")
            return self.name
        
        destiny = self.connections[direction]

        if destiny not in rooms:
            print("Direcao invalida")
            return self.name
        
        if self.name == "sala_de_jantar" and direction == "west":
            # Verifica se o jogador tem (ou já usou) a chave prata
            if not player.chave_usada:
                print("A porta para o oeste está trancada. Parece precisar de uma chave prateada.")
                return self.name  # não move o jogador
        
        if self.name == "escadaria_secreta" and direction == "down":
            # Verifica se o jogador tem (ou já usou) a chave prata
            if not player.corda_usada:
                print("Voce nao pode descer. Parece precisar de uma corda longa.")
                return self.name  # não move o jogador

        # Caso contrário, movimento é permitido
        return destiny
    

    def removeItem(self, nome_item):
        for item in self.itens:
            if nome_item in item:
                self.itens.pop(nome_item)
                return

    def addItem(self, nome, desc):
        self.itens[nome] = desc
