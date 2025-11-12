from fight import calculate_hit  
from read_from_file import read_data


villains = read_data(r"data/villains.txt")
hero = read_data(r"data/heroes.txt")

hero_weapon = read_data("data/weapons.txt")
villian_weapon = read_data("data/villains.txt")

print(villains)
print(hero)


hero_hit = calculate_hit(hero, hero_weapon)
villian_hit = calculate_hit(villains, villian_weapon)

print(f"{hero} uses {hero_weapon} and hits with power {hero_hit}.")
print(f"{villains} uses {villian_weapon} and hits with power {villian_hit}.")


if hero_hit > villian_hit:
    print(f"{hero} saves the day")
elif villian_hit > hero_hit:
    print(f"{villains} and the dark side wins")
else:
    print("it is a tie")
    
