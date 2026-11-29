# flyweight class to store intrinsic properties of tree
class TreeType:
    def __init__(self, name, color, texture):
        self.name = name
        self.color = color
        self.texture = texture

    def draw(self, x: int, y: int):
        print(f"Drawing tree at {x}, {y} with name {self.name}")

class Tree:
    def __init__(self, x: int, y: int, tree_type: TreeType):
        self.x = x
        self.y = y
        self.tree_type = tree_type

    def draw(self):
        self.tree_type.draw(self.x, self.y)

class TreeFactory:
    tree_type_map = {}

    @staticmethod
    def get_tree_type(name: str, color: str, texture: str):
        key = (name, color, texture)
        if key not in TreeFactory.tree_type_map:
            TreeFactory.tree_type_map[key] = TreeType(name, color, texture)
        return TreeFactory.tree_type_map[key]
    
class Forest:
    def __init__(self):
        self.trees: list[Tree] = []

    def plant_tree(self, x: int, y: int, name: str, color: str, texture: str):
        tree_type = TreeFactory.get_tree_type(name, color, texture)
        self.trees.append(Tree(x, y, tree_type))

    def draw(self):
        for tree in self.trees:
            tree.draw()

