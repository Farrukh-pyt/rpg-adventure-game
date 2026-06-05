import random

player_hp = 100
player_attack = 15
gold = 20
xp = 0
level = 1
potions = 2

print("=== RPG Adventure Game ===")

while player_hp > 0:

    print("\n====== PLAYER ======")
    print("Level:", level)
    print("HP:", player_hp)
    print("Gold:", gold)
    print("XP:", xp)
    print("Potions:", potions)

    print("\n1. Fight Monster")
    print("2. Use Potion")
    print("3. Shop")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":

        monster_hp = random.randint(30, 60)
        monster_attack = random.randint(5, 15)

        print("\nA monster appeared!")

        while monster_hp > 0 and player_hp > 0:

            print("\nMonster HP:", monster_hp)

            action = input("Attack? (yes): ")

            if action.lower() == "yes":

                damage = random.randint(
                    player_attack - 5,
                    player_attack + 5
                )

                monster_hp -= damage

                print("You dealt", damage, "damage!")

                if monster_hp > 0:
                    player_hp -= monster_attack

                    print(
                        "Monster hit you for",
                        monster_attack,
                        "damage!"
                    )

        if player_hp > 0:

            reward_gold = random.randint(10, 30)
            reward_xp = random.randint(20, 40)

            gold += reward_gold
            xp += reward_xp

            print("\nMonster defeated!")
            print("Gold earned:", reward_gold)
            print("XP earned:", reward_xp)

            if xp >= level * 100:

                level += 1
                player_attack += 5
                player_hp += 25

                print("\nLEVEL UP!")
                print("You are now level", level)

    elif choice == "2":

        if potions > 0:
            player_hp += 30

            if player_hp > 100 + (level - 1) * 25:
                player_hp = 100 + (level - 1) * 25

            potions -= 1

            print("Potion used!")

        else:
            print("No potions left.")

    elif choice == "3":

        print("\nPotion = 20 Gold")

        if gold >= 20:

            buy = input("Buy potion? (yes/no): ")

            if buy.lower() == "yes":
                gold -= 20
                potions += 1

                print("Potion purchased!")

        else:
            print("Not enough gold.")

    elif choice == "4":
        break

    else:
        print("Invalid choice.")

if player_hp <= 0:
    print("\nGame Over!")
