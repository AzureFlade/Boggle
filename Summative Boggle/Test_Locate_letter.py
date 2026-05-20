import boggle_game

board = [['H', 'R', 'Z', 'Q'],
    ['C', 'X', 'I', 'D'],
    ['M', 'P', 'S', 'U'],
    ['G', 'K', 'A', 'O']]

def test_locate_letter():
    print(boggle_game.locate_letter("SIR",board), ([2,2]))
    print(boggle_game.locate_letter("HI",board), ([0,0]))
    print(boggle_game.locate_letter("ZOO",board), (None))