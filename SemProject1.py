#Name:
#Class: 5th Hour
#Assignment: Semester Project 1

import random, time


#Due to weird time travelling circumstances beyond explanation, you find yourself in 2018 or so
#working for Larian Studios. Currently, they are working on the early prototypes of the hype
#upcoming game "Baldur's Gate 3". BG3 is a game that uses the Dungeons & Dragons 5th edition rules
#as its framework for gameplay. You have been given a basic dictionary of some of the main hero
#characters and some of the enemies they may face, and are tasked with making an early prototype
#of one of the party members fighting against an enemy until one of them hits zero HP (dies).

partyDict = {
    "Laezel" : {
        "HP" : 48,
        "Init" : 1,
        "AC" : 17,
        "AtkMod": 6,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 3
    },
    "Shadowheart" : {
        "HP" : 40,
        "Init" : 1,
        "AC" : 18,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 3,
    },
    "Gale" : {
        "HP" : 32,
        "Init" : 1,
        "AC" : 14,
        "AtkMod": 6,
        "Damage" : random.randint(1,10) + random.randint(1,10),
    },
    "Astarion" : {
        "HP" : 40,
        "Init" : 3,
        "AC" : 14,
        "AtkMod": 5,
        "Damage" : random.randint(1,8) + random.randint(1,6) + 4,
    }
}

enemyDict = {
    "Goblin" : {
        "HP" : 7,
        "Init" : 0,
        "AC" : 12,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 2
    },
    "Orc": {
        "HP" : 15,
        "Init": 1,
        "AC" : 13,
        "AtkMod": 5,
        "Damage" : random.randint(1,12) + 3
    },
    "Troll": {
        "HP" : 84,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 4
    },
    "Mindflayer": {
        "HP" : 71,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + 4
    },
    "Dragon": {
        "HP" : 127,
        "Init": 2,
        "AC" : 18,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + random.randint(1,8) + 4
    },
}

#Combat consists of these steps:

#1. Rolling for 'initiative' to see who goes first. This is determined by rolling a
#20-sided die (d20) and adding their initiative modifier (If the roll is the same,
#assume the hero goes first).

# 2. Rolling to attack. This is determined by rolling a 20-sided die (d20) and adding their
# attack modifier. The attack hits if it matches or is higher than the target's Armor Class (AC).
# If the d20 rolled to attack is an unmodified ("natural") 20, the attack automatically hits and
# the character deals double damage. If the d20 rolled to attack is an unmodified ("natural") 1,
# the attack automatically misses

# 3. If the attack hits, roll damage and subtract it from the target's hit points.

# 4. The second in initiative rolls to attack (and rolls damage) afterwards.

# 5. Repeat steps 2-5 until one of the characters is dead.

dice = random.randint(1,20) + partyDict["Laezel"]["Init"]
dice2 = random.randint(1,20) + enemyDict["Orc"]["Init"]

print("Laezel vs Orc")
x = input("Roll die?")
if x == "yes":
    print(dice)
elif x == "no":
    print("too Bad.")
    print(dice)

x = input("Roll second dice?")
if x == "yes":
    print(dice2)
elif x == "no":
    print("too Bad.")
    print(dice2)

if dice > dice2:
    print("Laezel goes first!")
    laezel_turn = True
elif dice < dice2:
    print("Orc goes first!")
    laezel_turn = False
elif dice == dice2:
    print("Hero goes first!")
    laezel_turn = True

dice3 = random.randint(1,20) + partyDict["Laezel"]["AtkMod"]
dice4 = random.randint(1,20) + enemyDict["Orc"]["AtkMod"]
a = input("Roll dice?")


if dice > dice2:
    print(a)
elif dice < dice2:
    print(a)
elif dice == dice2:
    print(a)


if a == "yes" and dice > dice2:
    print(dice3)
elif a == "no" and dice > dice2:
    print("too Bad.")
    print(dice3)
elif a == "yes" and dice < dice2:
    print(dice4)
elif a == "no" and dice < dice2:
    print("too Bad.")
    print(dice4)

if dice3 > 13:
    print("HIT you rolled a!")
    print(dice3)
    print("your health is currently at")
    print(enemyDict["Orc"]["HP"])
    print("your health is now at")
    print(enemyDict["Orc"]["HP"] - dice3)
elif dice3 < 13:
    print("miss...laezel up.")

if dice3 > 15:
    print("GAME OVER!")
    exit()
elif dice3 == 15:
    print("GAME OVER!")
    exit()
else:
    print()


z = input("Roll dice?")

dice5 = random.randint(1,20)
dice6 = random.randint(1,20)

if dice5 > 17:
    print("HIT! You rolled a!")
    print(dice5)
    print("your health is currently at")
    print(partyDict["Laezel"]["HP"])
    print("Your new health is now at")
    print(partyDict["Laezel"]["HP"] - dice5)
elif dice5 == 17:
    print("HIT you rolled a 17!")
    print(dice5)
    print("your health is currently at")
    print(partyDict["Laezel"]["HP"])
    print("Your new health is now at")
    print(partyDict["Laezel"]["HP"] - dice5)
elif dice5 < 17:
    print("miss...Laezel back up.")

if dice5 > 48:
    print("GAME OVER!")
    exit()
elif dice5 == 48:
    print("GAME OVER!")
    exit()
else:
    print()



j = input("Roll dice?")
if j == "yes":
    print(dice6)
elif j == "no":
    print("too bad.")

if dice6 > 13:
    print("HIT you rolled a!")
    print(dice6)
    print("your health is currently at")
    print(enemyDict["Orc"]["HP"])
    print("your health is now at")
    print(enemyDict["Orc"]["HP"] - dice6)
elif dice6 == 13:
    print("HIT you rolled a 13!")
else:
    print("miss...Orc back up.")

if dice3 > 15:
    print("GAME OVER!")
    exit()
elif dice3 == 15:
    print("GAME OVER!")
    exit()
else:
    print()