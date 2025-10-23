from init_game import *
def create_player():
    p1 = {"player":1,"score":[]}
    p2 = {"player":2,"score":[]}
    return [p1,p2]
def show(list):
    sum1 = sum(list[0]["score"])
    sum2 = sum(list[1]["score"])
    return {1:sum1,2:sum2}
def play():
    players = create_player()
    while True:
        print(show(players))
