import random

play_game = "yes"

while play_game == "yes":
     hero = "Superman"
     enemy = "Parasites"
     score = 0
     again = "yes"
     difficulty = input("Choose difficulty (easy / normal / hard ):  ").lower()
     infected = False
     if difficulty == "easy":
        parasites_left = 10
        shields = 4
     elif difficulty == "hard":
         parasites_left = 25
         shields = 2
     else:
        print("Normal mode selected!")
        parasites_left = 15
        shields = 3

        max_parasites = parasites_left   

     print("Welcome", hero, "There is", parasites_left, "of", enemy, "So good luck!")

     while again == "yes":
         chance = random.randint(1, max_parasites)
         try:
            guess = int(input(f"Pick Parasite 1 to {max_parasites}:   "))
         except ValueError:
             print(f"Invalid input! Pick a number between 1 and {max_parasites} only!")
             continue

         if guess < 1 or guess > max_parasites:
            print(f"Invalid input! Pick a number between  1 and {max_parasites} only!")
            continue
        

         if chance <=  7:
             score += 10
             parasites_left -= 1
             print(
                 "HIT! Score:",
                 score,
                 "| Parasites left:",
                 parasites_left,
                 "| Shields:",
                 shields,
            )
         elif chance <= 11:
             print("MISSED! Keep winning!!")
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

         again = input("Keep fighting? (yes/no): ")
         

     if infected  ==  True:
         print("\n--- Game 2:Destroying the Earth ---")
         earth_hp = 100
         while earth_hp > 0:
             input("Press Enter to unleash Parasite attack on Earth! ")
             damage = random.randint(25,50)
             earth_hp -= damage
             print("Earth took", damage, "damage! Earth HP left:", earth_hp)
         print("Earth destroyed!! Infected Superman & Parasites Win! Bad Ending.")
     elif parasites_left == 0:
         print(
             "\nULTIMATE VICTORY! Superman wiped out all the Parasites! Final"
             " Score:",
             score,
        )
     else:
         print("\nHero Superman retreated safely! Good ending. Final Score:", score)
     play_game = input("\nWould you like to try again? (yes/no): ").lower()


print("Thanks for playing! Hope to see you again!")
