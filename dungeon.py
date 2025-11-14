###################################
# Name: Naima Tomic
# Date: 13-11-2025
# Dungeon Monster Game
###################################


import random 

hp = 20
gold = 0

print("Welcome to the misty Dungeon... Beware of monsters and traps!")
print("Your mission is to collect as much gold as possible and survive.")
print("\nYour current HP: ", hp)
print("Your current gold: ", gold)

while hp > 0:
  input("\nPress Enter to explore the dungeon...")

  encounter = random.choice(["monster", "treasure", "trap", "nothing", "ghost", "merchant", "statue"])

  if encounter == "monster":
    print("\nAs your walking down the halls, you hear heavy footsteps...")
    print ("A wild monster emerges from the shadows. It has its hair in a bun and wears glasses...")
    print ("Wait! That looks exactly like your friend Teopedora!")
    print("Except now she looks furious and hungry for human flesh!")

    monster_hp = random.randint(6, 14)

    while monster_hp > 0 and hp > 0:
      print("\nYour HP: ", hp)
      print("Teopedora's HP: ", monster_hp)
      action = input("Do you want to (a)ttack or (r)un?") .lower()

      if action == "a":
        dmg = random.randint(3, 7)
        monster_hp -= dmg
        print(f"You slash the Teopedora Monster for {dmg} damage!")

        if monster_hp <= 0: 
          print("You defeated the the Teopedora Monster!")
          loot = random.randint(5, 20)
          gold += loot
          print(f"You found {loot} gold in her bag!")
          break

        monster_dmg = random.randint(2, 6)
        hp -= monster_dmg
        print(f"The Teopedora Monster attacks you with a labubu for {monster_dmg} damage!")

      elif action == "r":
        print("You turn and run as fast as you can, escaping the Teopedora Monster!")
        print("The monster starts screaming something about labubus behind you.")
        break

      else: 
        print("Invalid action! Try again.")

      print("\n STATUS UPDATE:")
      print("Your current HP: ", hp)
      print("Your current gold: ", gold)

  elif encounter == "treasure":
    print("\nYou find a dusty treasure chest in a corner of the dungeon.")
    print("You open it cautiously...")
    treasure = random.randint(5, 18)
    gold += treasure
    print(f"Inside the treasure you find {treasure} gold!")

    print("\n STATUS UPDATE:")
    print("Your current HP: ", hp)
    print("Your current gold: ", gold)

  elif encounter == "trap":
    print("\nAs you walk down a dark corridor, you suddenly hear a click beneath your foot...")
    print("A bunch of darts shoot out at you from the walls!")
    trap_dmg = random.randint(3, 10)
    hp -= trap_dmg
    print(f"You are hit and lose {trap_dmg} HP!")

    print("\n STATUS UPDATE:")
    print("Your current HP: ", hp)
    print("Your current gold: ", gold)

  elif encounter == "ghost":
    print("\nA chilling breeze passes through you...")
    print("A low, raspy voice whispers your name...")
    print("A ghostly figure appears before you, its hollow eyes staring into your soul...")
    print("The Ghost says: 'Turn away if you value your life!'")

    choice = input("\nDo you (l)isten or (i)gnore? ").lower()

    if choice == "l":
      gold_found = random.randint(5, 15)
      gold += gold_found
      print("\nThe ghost nods and disappears, leaving behind a small pouch of gold.")
      print(f"You found {gold_found} gold!")
    if choice == "i":
      print("\nThe ghost shrieks loudly and goes through you, chilling you to the bone.")
      dmg = random.randint(4, 10)
      hp -= dmg
      print(f"You lose {dmg} HP!")
    else:
      print("You hesitate and the ghost vanishes without affecting you.")

    print("\n STATUS UPDATE:")
    print("Your current HP: ", hp)
    print("Your current gold: ", gold)

  elif encounter == "merchant":
    print("\nYou encounter a wandering merchant in the dungeon.")
    print("He offers to sell you a health potion for 10 gold.")
    choice = input("\nDo you want to (b)uy the potion or (i)gnore the merchant? ").lower()

    if choice == "b":
      if gold >= 10:
        gold -= 10
        heal = random.randint(8, 15)
        hp += heal
        print(f"You buy the potion and drink it, restoring {heal} HP!")
      else:
        print("You don't have enough gold to buy the potion.")
    else:
      print("You ignore the merchant and continue on your way.")

    print("\n STATUS UPDATE:")
    print("Your current HP: ", hp)
    print("Your current gold: ", gold)

  elif encounter == "statue":
    print("\nYou come across an ancient statue in the dungeon.")
    print("It looks like it might be valuable.")
    choice = input("\nDo you want to (t)ake the statue or (l)eave it? ").lower()

    if choice == "t":
      print("As you try to take the statue, it suddenly comes to life!")
      statue_dmg = random.randint(5, 12)
      hp -= statue_dmg
      print(f"The statue attacks you, causing {statue_dmg} damage!")
      
    else:
      print("You wisely decide to leave the statue alone.")

    print("\n STATUS UPDATE:")
    print("Your current HP: ", hp)
    print("Your current gold: ", gold)

  elif encounter == "nothing":
    print("\nThe dungeon is weirdly quiet... Nothing happens.")

    print("\n STATUS UPDATE:")
    print("Your current HP: ", hp)
    print("Your current gold: ", gold)

print("\nGame over! You collected a total of", gold, "gold and have", hp, "HP remaining.")
print("Thanks for playing!")
print("\nThe misty Dungeon awaits your return...")
