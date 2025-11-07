class Player:
    def __init__(self, max_itens):
        self.inventory = []
        self.max_itens = max_itens
        self.chave_usada = False
        self.corda_usada = False

    def getItem(self, room, nome_item):
        if nome_item in room.itens:
            if len(self.inventory) < self.max_itens:
                desc = room.itens[nome_item]
                self.inventory.append({nome_item: desc})
                print(f"Você coletou {nome_item}: {desc}")
                room.removeItem(nome_item)
                return
            else:
                print("Inventário cheio! Não é possível coletar mais itens.")
                return
            
        print("Nao eh possivel coletar item")

    def dropItem(self, room, nome_item):
        for item in self.inventory:
            if nome_item in item:
                desc = item[nome_item]
                room.addItem(nome_item, desc)
                self.inventory.remove(item)
                print(f"Você deixou o item '{nome_item}' na sala.")
                return
            
        print(f"O item '{nome_item}' não está no seu inventário.")

    def getInventory(self):
        return self.inventory
    
    def combat(self, room):
        if room.monster:
            monster = room.monster
            nome_monstro = monster.name
            item_derrota = monster.defeat_item

            print(f"Um {nome_monstro} aparece! {monster.description}")

            # Verifica se o jogador possui o item necessário no inventário
            for item in self.inventory:
                if item_derrota in item:
                    print(monster.defeat_message)
                    # Monstro derrotado: remove da sala
                    room.monster = None
                    return True 

            # jogador não tem item necessário
            print(f"Você não tem o item '{item_derrota}' para derrotar o {nome_monstro}!")
            print("Você foi derrotado...")
            return False 
        
    def useItem(self, room, nome_item):
        if not room.use:
            print("Nao ha nada para ser usado aqui")
            return 

        for use in room.use:
            if use["item"] == nome_item:
                print(use["description"])
                action = use["action"]

                if action == "sumir com item":
                    for item in self.inventory:
                        if nome_item in item:
                            self.inventory.remove(nome_item)
                            print(f"{nome_item} foi removido do inventario")
                            return 
                
                elif action == "abrir nova direção":
                    if nome_item == "chave_prata":
                        self.chave_usada = True
                    elif nome_item == "corda_longa":
                        self.corda_usada = True
                
        print("Este item nao pode ser usado aqui")

