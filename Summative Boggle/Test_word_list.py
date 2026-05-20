import boggle_game

boggle_game.Used_words = ["HOUSE"]

def test_word_list():
    print(boggle_game.word_list("KNIGHTS"),(True))
    print(boggle_game.word_list("CASTLE"),(True))
    print(boggle_game.word_list("HOUSE"),(False))