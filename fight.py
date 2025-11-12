
import  random

def calculate_hit(name, weapon):
    bass = len(name)
    boonus = random.randint(0, len(weapon))

    return bass + boonus