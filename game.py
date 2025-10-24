from init_game import *
def create_player():
    p1 = {"player":1,"score":[]}
    p2 = {"player":2,"score":[]}
    return [p1,p2]
def show(list):
    sum1 = sum(list[0]["score"])
    sum2 = sum(list[1]["score"])
    return {1:sum1,2:sum2}

def round_play(players):
    passs = 0
    print(show(players))
    print("now the turn is 1")
    input_turn = input("if you want play enter r if you want pass enter p")
    turn = turn_decision(input_turn)
    if turn == "r":
        result = roll_two_d6()
        print("dice 1 =",result[0],"dice 2 =",result[1])
        result = result[0]+result[1]
        players[0]["score"].append(result)
        print("the sum is",result)
        print("all the game have your",show(players))
        booli = is_exact_100(sum(players[0]["score"]))
        if booli == True:
            return 1
        booli = is_bust(sum(players[0]["score"]))
        if booli == True:
            return 2
    elif turn == "p":
        passs += 1
    print("now the turn is 2")
    input_turn = input("if you want play enter r if you want pass enter p")
    turn = turn_decision(input_turn)
    if turn == "r":
        result = roll_two_d6()
        print("dice 1 =",result[0],"dice 2 =",result[1])
        result = result[0]+result[1]
        players[1]["score"].append(result)
        print("the sum is",result)
        print("all the game have your",show(players))
        booli = is_exact_100(sum(players[1]["score"]))
        if booli == True:
            return 2
        booli = is_bust(sum(players[1]["score"]))
        if booli == True:
            return 1
    elif turn == "p":
        passs+=1
    if passs == 2:
        win = closer_to_target(players[0]["score"], players[1]["score"])
        if win == 1:
            return 1
        elif win == 2:
            return 2
        else:
            print("we going to tie breker")
            win = tie_breaker()
            if win == 1:
                return 1
            else:
                return 2
    return players





