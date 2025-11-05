class Monster:
    def __init__(self, name=None, description=None, defeat_item=None, defeat_message=None):
        self.name = name
        self.description = description
        self.defeat_item = defeat_item
        self.defeat_message = defeat_message

    def __repr__(self):
        return f"<Monster name={self.name}>"