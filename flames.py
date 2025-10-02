class FlamesGame:
    def __init__(self, name1: str, name2: str):
        self.name1 = name1.lower().replace(" ", "")
        self.name2 = name2.lower().replace(" ", "")

    def compute(self):
        # Remove common letters
        name1_list = list(self.name1)
        name2_list = list(self.name2)

        for letter in self.name1:
            if letter in name2_list:
                name1_list.remove(letter)
                name2_list.remove(letter)

        total_count = len(name1_list) + len(name2_list)

        if total_count == 0:
            return "Not compatible! Single forever </3"

        flames = list("FLAMES")
        index = 0
        while len(flames) > 1:
            index = (index + total_count - 1) % len(flames)
            flames.pop(index)

        result_map = {
            "F": "Friendship",
            "L": "Love",
            "A": "Affection",
            "M": "Marriage",
            "E": "Enemy",
            "S": "Sibling",
        }
        return result_map[flames[0]]


if __name__ == "__main__":
    print("✨ Welcome to the FLAMES Game ✨")
    name1 = input("Your Name : ")
    name2 = input("Crush Name : ")

    game = FlamesGame(name1, name2)
    result = game.compute()
    print(f"\n{name1} ❤️  {name2} = {result}")
