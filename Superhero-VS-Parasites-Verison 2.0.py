import random

try:
    with open("highscore.txt", "r") as file:
        high_score = int(file.read())
except (FileNotFoundError, ValueError):
    high_score = 0

print("Yo! All-Time High Score:", high_score)
play_game = "yes"

while play_game == "yes":
    hero = "Superman"
    enemy = "Parasites"
    score = 0
    again = "yes"
    difficulty = input("Choose difficulty (Easy / Normal / Hard ):  ").lower().strip()
    infected = False
    frozen = False

    if difficulty == "easy":
        parasites_left = 11
        shields = 4
        fires = 0
        ice = 1
        loot_max = 11

    elif difficulty == "hard":
        parasites_left = 17
        shields = 5
        fires = 4
        ice = 3
        loot_max = 5

    else:
        print("Normal mode selected!")
        parasites_left = 13
        shields = 3
        fires = 2
        ice = 2
        loot_max = 7

    max_parasites = parasites_left

    print("Welcome", hero, "There is", parasites_left, "of", enemy, "So good luck!")

    while again == "yes":
        print("\n --- SUPERMAN's TURN --- ")
        print("1. Normal Punch (1 Damage)")
        print("2. Heat Vision Laser (2 Damage | Fire Energy)")
        print("3. Freeze Breath Defense (Prevent Damage | Ice Cubes)")
        print(f"Fire Energy : {fires}")
        print(f"Ice Cubes : {ice}")
        attack = input("Choose attack or defense: (1 , 2 or 3):")
        if attack != "1" and attack != "2" and attack != "3":
            print("Invalid attack or defense! Using Normal punch instead. ")
            attack = "1"

        if attack == "2" and fires <= 0:
            print("No Fire Energy left! Using Normal Punch instead.")
            attack = "1"
        elif attack == "3" and ice <= 0:
            print("No Ice Cubes left! Using Normal Punch instead.")
            attack = "1"
        chance = random.randint(1, max_parasites)
        try:
            guess = int(input(f"Pick Parasite 1 to {max_parasites}:   "))
        except ValueError:
            print(f"Invalid input! Pick a number between 1 and {max_parasites} only!")
            continue

        if guess < 1 or guess > max_parasites:
            print(f"Invalid input! Pick a number between  1 and {max_parasites} only!")
            continue

        if attack == "3":
            ice -= 1
            frozen = True
            print("You just froze a parasite! Used 1 Ice Cube.")

        if chance <= 7:
            if attack == "2":
                score += 20
                parasites_left -= 2
                fires -= 1
                print("HEAT VISION LASER HIT!")
            else:
                score += 10
                parasites_left -= 1

            if parasites_left < 0:
                parasites_left = 0

            print(
                "HIT! Score:",
                score,
                "| Parasites left:",
                parasites_left,
                "| Shields:",
                shields,
            )

        elif chance <= 9:
            print("MISSED! Keep winning!!")
            if attack == "2":
                fires -= 1
        else:
            if attack == "2":
                fires -= 1
            if frozen == True:
                print(" Parasites are now Frozen! They cannot attack.")
                frozen = False
            else:
                shields -= 1
                if shields > 0:
                    print("WARNING! A Parasite broke a shield! Shields left:", shields)
                else:
                    print("You got infected,Now you must destroy the Earth!")
                    infected = True
                    break

        if parasites_left == 0:
            break
        loot_drop = random.randint(1, loot_max)
        if loot_drop <= 2:
            fires += 1
            print("Bonus! You absorbed +1 Fire Energy from the sun!")
        elif loot_drop == 3:
            ice += 1
            print("Bonus! You digged +1 Ice cube from the Polar!")

        again = input("Keep fighting? (yes/no): ").lower().strip()

    if infected == True:
        print("\n--- Game 2:Destroying the Earth ---")
        earth_hp = 100
        while earth_hp > 0:
            input("Press Enter to unleash Parasite attack on Earth! ")
            damage = random.randint(25, 50)
            earth_hp -= damage
            if earth_hp < 0:
                earth_hp = 0 
            print("Earth took", damage, "damage! Earth HP left:", earth_hp)
        print("Earth destroyed!! Infected Superman & Parasites Win! Bad Ending.")
    elif parasites_left == 0:
        if difficulty == "easy":
            queen_hp = 0
        elif difficulty == "hard":      
            queen_hp = 40
            print("!!WARNING!! THE QUEEN AND 2 GUARDS AWAKENED!!")
        else:
            queen_hp = 20
            print("!!WARNING!! THE QUEEN AND 2 GUARDS AWAKENED!!")
        
        guard_parasites = 2
        super_charge = 1
        while queen_hp > 0 and shields > 0:
            print("\n --- QUEEN BATTLE --- ")
            print(
                "Queen HP:",
                queen_hp,
                "Guards:",
                guard_parasites,
                "Superman's Shields:",
                shields,
                "Super Charge:",
                super_charge,
            )

            boss_attack = input("Choose 1 = Regular punch | 2 = Super Punch:")
            if boss_attack != "1" and boss_attack != "2":
                print("Invalid move! Superman defaulted to Regular Punch!")
                boss_attack = "1"

            if boss_attack == "2" and super_charge < 2:
                print("Super Charge NOT ready! Need 2 Charges! Using Regular Punch instead.")
                boss_attack = "1"

            if boss_attack == "1":
                super_charge += 1
                if guard_parasites > 0:
                    guard_parasites -= 1
                    print("FLING!! Superman punched a Guard Parasite out of the sky!")
                else:
                    queen_hp -= 4
                    print("BOOM!! Direct hit on the Queen!")
            elif boss_attack == "2":
                super_charge = 0
                if guard_parasites > 0:
                    guard_parasites = 0
                    print(
                        "!!BOOM!! SUPER PUNCH BLAST! All Guard Parasites WIPED OUT!!"
                    )
                else:
                    queen_hp -= 12
                    print("!!BOOM!! !!BOOM!! !!BOOM!! The Queen took a SEVERE HIT  from your super punch blast!")
            if queen_hp > 0:
                if guard_parasites > 0:
                    guard_roll = random.randint(1, 3)
                    if guard_roll <= 2:
                        shields -= 1
                        print("NOO! A Guard broke a shield! Shields:", shields)
                    else:
                        print("WHOOSH! Congrats! Superman dodged the Guard Parasites!")
                else:
                    queen_roll = random.randint(1, 4)

                    if queen_roll == 1:
                        if fires > 0:
                            fires -= 1
                            print("ACID SPIT!! Queen freezed 1 Fire Energy!")
                        elif ice > 0:
                            ice -= 1
                            print("ACID SPIT!! Queen melted 1 Ice Cube!")
                    elif queen_roll == 2:
                        shields -= 1
                        print("QUEEN STRIKE!! Shields left:", shields)

                    else:
                        print("WHOOSH!! Congrats! Superman dodged the Queen's claws!")
        if queen_hp <= 0:
            if difficulty != "easy":
                score += 100
                print("!!YOO!! Congrats! You just defeated the Queen and got 100 Bonus Points!!")
                    
            print(
                "\nULTIMATE VICTORY! Superman wiped out all the Parasites! Final" " Score:",
                score,
                )
        else:
            print("!!NOO!! You just lost to the Queen Parasite!!")

    else:
        print("\nHero Superman retreated safely! Good ending. Final Score:", score)

    if score > high_score:
        print("!!NEW HIGH SCORE!!:", score)
        high_score = score
        with open("highscore.txt", "w") as file:
            file.write(str(high_score))

    play_game = input("\nWould you like to try again? (yes/no): ").lower().strip()


print("Thanks for playing! Hope to see you again!")
