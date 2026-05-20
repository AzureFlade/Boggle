import boggle_game

def test_valid():
    print(boggle_game.valid("HOUSE"), (True))
    print(boggle_game.valid("A"), (False))
    print(boggle_game.valid("DIERG"), (False))
    print(boggle_game.valid("12"), (False))