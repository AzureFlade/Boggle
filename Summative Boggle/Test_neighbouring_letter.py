import boggle_game

board = [['H', 'R', 'Z', 'Q'],
    ['C', 'X', 'I', 'D'],
    ['M', 'P', 'S', 'U'],
    ['G', 'K', 'A', 'O']]

First = [2,2]

def test_neighbouring_letter():
    print(boggle_game.neighbouring_letters(First,board,"SIR"),(True))
    print(boggle_game.neighbouring_letters(First,board,"SAD"),(False))
    print(boggle_game.neighbouring_letters(First,board,"SAPA"),(False))