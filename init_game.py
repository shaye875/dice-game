import random


def roll_two_d6():
    import random
    dice_1 = random.randint(1, 6)
    dice_2 = random.randint(1, 6)
    return (dice_1, dice_2)


def is_bust(score):
    if score > 100:
        return True
    else:
        return False
def is_exact_100(score: int):
    if score == 100:
        return True
    else:
        return False

def closer_to_target(a: int, b: int, target: int = 100):
    if a > b:
        return a
    elif b > a:
        return b
    else:
        return None

def tie_breaker(roller):
    while True:
        dice_1 = random.randint(1,6)
        dice_2 = random.randint(1,6)
        dice_3 = random.randint(1,6)
        dice_4 = random.randint(1,6)
        if dice_1+dice_2 > dice_3+dice_4:
            return 1
        elif dice_3+dice_4 > dice_1+dice_2:
            return 2

def turn_decision(input_fn):
    while True:
        input = input("please enter r or p")
        if input == "r":
            return "r"
        elif input == "p":
            return "p"


