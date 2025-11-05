import read_json
from room import Room
from player import Player
import monstro

rooms_data = read_json.data.get("rooms", {})
rooms = {}

player = Player(read_json.data.get("max_itens"))

for nome, atributos in rooms_data.items():
    description = atributos.get("description", "")
    itens = atributos.get("itens", {})
    monster = atributos.get("monster")
    use = atributos.get("use", [])

    # Identifica conexoes
    connections = {
        k: v for k, v in atributos.items()
        if k not in ("description", "itens", "monster", "use")
    }

    # Cria e armazena o objeto Room
    rooms[nome] = Room(nome, description, connections, itens, monster, use)

current_room = read_json.data.get("main") 
exit_room = read_json.data.get("exit")   

print(exit_room)

while True:
    rooms[current_room].show_info()

    if rooms[current_room].name == exit_room:
        break 

    if rooms[current_room].monster:
        if not player.combat(rooms[current_room]):
            break

    
    action = input("O que deseja fazer: Movimentar, Usar (item) ou Sair: ").lower().strip()

    if action == "movimentar":
        direction = input("Para onde deseja ir: ").lower().strip()
        current_room = rooms[current_room].mov(direction, rooms)

    elif action == "usar":

        item_action = input("Voce deseja (pegar) item, (usar) item, (soltar) item ou (listar) inventario: ")

        if item_action == "pegar":
            nome_item = input("Qual item deseja pegar: ") 
            player.getItem(rooms[current_room], nome_item)

        elif item_action == "listar":
            inventario = player.getInventory()
            for item in inventario:
                for name, desc in item.items():
                    print(f"{name}: {desc}")

        elif item_action == "soltar":
            nome_item = input("Qual item deseja soltar: ")
            player.dropItem(rooms[current_room], nome_item)

        elif item_action == "usar":
            nome_item = input("Qual item deseja usar: ")
            if player.useItem(rooms[current_room], nome_item):
                rooms[current_room] = rooms[exit_room]


    elif action == "sair":
        break
    
    
