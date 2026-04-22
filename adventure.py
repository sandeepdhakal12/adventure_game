import sys

STARTING_HEALTH = 100
HEALTH_PENALTY = 10
WIN_ITEMS = {"treasure", "rare herbs"}


class Player:
    def __init__(self, name):
        self.name = name
        self.health = STARTING_HEALTH
        self.inventory = []

    @property
    def is_alive(self):
        return self.health > 0

    def has_item(self, item):
        return item in self.inventory

    def pick_up(self, item):
        if not self.has_item(item):
            self.inventory.append(item)

    def take_damage(self, amount=HEALTH_PENALTY):
        self.health -= amount

    def show_status(self):
        print("-" * 30)
        print(f"HEALTH:    {self.health}")
        print(f"INVENTORY: {', '.join(self.inventory) if self.inventory else 'empty'}")
        print("-" * 30)


def check_win(player):
    if WIN_ITEMS.issubset(player.inventory):
        print("\n WINNER! ")
        print("You have secured the Treasure and the Rare Herbs.")
        print("The kingdom is saved! You win the game.")
        sys.exit()


def check_lose(player):
    if not player.is_alive:
        print("\n GAME OVER ")
        print("Your health has reached 0. You collapsed in the wilderness.")
        sys.exit()


def stay_still(player):
    print(f"\n{player.name}, you decide to stay where you are...")
    print("You feel yourself getting weaker.")
    player.take_damage()


def explore_dark_woods(player):
    print(f"\n{player.name}, you step into the dark woods...")
    if not player.has_item("lantern"):
        print("You picked up a lantern!")
        player.pick_up("lantern")
    else:
        print("The woods are quiet. There is nothing else here.")


def explore_mountain_pass(player):
    print(f"\n{player.name}, you head toward the mountain pass...")
    if not player.has_item("map"):
        print("You picked up a map!")
        player.pick_up("map")
    else:
        print("The view is great, but you've already found the map.")


def explore_cave(player):
    print(f"\n{player.name}, you enter the deep cave...")
    if not player.has_item("lantern"):
        print("It's too dark! You trip and take damage.")
        player.take_damage()
    else:
        print("Your lantern lights the way! You found the treasure!")
        player.pick_up("treasure")


def explore_hidden_valley(player):
    print(f"\n{player.name}, you search for the hidden valley...")
    if not player.has_item("map"):
        print("Without a map, you get lost and take damage.")
        player.take_damage()
    else:
        print("The map reveals a secret path! You found the rare herbs!")
        player.pick_up("rare herbs")


ACTIONS = {
    "1": ("Take the left path into the dark woods.", explore_dark_woods),
    "2": ("Take the right path toward the mountain pass.", explore_mountain_pass),
    "3": ("Stay where you are.", stay_still),
}


def print_menu(player):
    print("\nYou find yourself in a dark forest...")
    print("You see two paths ahead:")
    for key, (label, _) in ACTIONS.items():
        print(f"    {key}. {label}")
    print("    Type 'i' to view your inventory.")
    print(f"\nWhat will you do (1-{len(ACTIONS)}, or i): ", end="")


def main():
    print("Welcome to the Adventure Game!")
    name = input("What is your name, adventurer? ").strip()
    player = Player(name)
    print(f"Welcome, {player.name}! Your journey begins now.")

    while True:
        print_menu(player)
        choice = input().strip().lower()

        if choice == "i":
            player.show_status()
        elif choice == "q":
            print("Thanks for playing!")
            break
        elif choice in ACTIONS:
            _, action = ACTIONS[choice]
            action(player)
            check_win(player)
            check_lose(player)
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()