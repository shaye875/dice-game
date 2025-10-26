if __name__ == "__main__":
    from game import *
    players = create_player("AI")
    win = round_play(players)
    while True:
      if win == 1:
        print("1 is win braaw!!!")
        break
      elif win == 2:
        print("2 is win braaw!!!")
        break
      elif win != 1 or 2 or "passs":
         win = round_play(win)