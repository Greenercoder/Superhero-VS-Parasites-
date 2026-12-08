import random

play_game = "yes"

while play_game == "yes":
     hero = "Superman"
     enemy = "Parasites"
     score = 0
     again = "yes"
     parasites_left = 50
     infected = False
     shields = 3

     print("Welcome", hero, "There is", parasites_left, "of", enemy, "So good luck!")

     while again == "yes":
         chance = random.randint(1, 50)
         guess = int(input("Pick spot 1 to 50:   "))
         if guess < 1 or guess > 50:
             print("Invaild spot! Pick a number bewteen 1 and 50 only!")
             continue

         if chance <= 23:
             score += 10
             print(
                 "HIT! Score:",
                 score,
                 "| Parasites left:",
                 parasites_left,
                 "| Shields:",
                 shields,
            )
         elif chance <= 40:
             print("MISSED! Keep winning!!")
         else:
             shields -= 1
             if shields > 0:
                print("WARNING! A Parasite broke a shield! Shields left:", shields)
             else:
              print("You got infected,Now you must destory the Earth!")
              infected = True
              break

            
         if parasites_left == 0:
             break

         again = input("Keep fighting? (yes/no): ")
         

     if infected  ==  True:
         print("\n--- Game 2:Destorying the Earth ---")
         earth_hp = 100
         while earth_hp > 0:
             input("Press Enter to unleash Parasite attack on Earth! ")
             damage = random.randint(25,50)
             earth_hp -= damage
             print("Earth took", damage, "damage! Earth HP left:", earth_hp)
         print("Earth destoryed!! Infected Superman & Parasites Win! Bad Ending.")
     elif parasites_left == 0:
         print(
             "\nULTIMATE VICTORY! Superman wiped out all 50 Parasites! Final"
             " Score:",
             score,
        )
     else:
         print("\nHero Superman retreated safely! Good ending. Final Score:", score)
     play_game = input("\nWould you like to try again? (yes/no): ").lower()


print("Thanks for playing! Hope to see you again!")
              
