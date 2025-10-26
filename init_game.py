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
        return 1
    elif b > a:
        return 2
    else:
        return None

def tie_breaker():
    while True:
        dice_1 = random.randint(1,6)
        print("now is 1 dice 1:",dice_1)
        dice_2 = random.randint(1,6)
        print("dice 2 is:",dice_2,"the sum is",dice_1+dice_2)
        dice_3 = random.randint(1,6)
        print("now is 2 dice 1:",dice_3)
        dice_4 = random.randint(1,6)
        print("dice 2 is:",dice_4,"the sum is",dice_3+dice_4)
        if dice_1+dice_2 > dice_3+dice_4:
            return 1
        elif dice_3+dice_4 > dice_1+dice_2:
            return 2

def turn_decision(input_fn):
        if input_fn == "r":
            return "r"
        elif input_fn == "p":
            return "p"


