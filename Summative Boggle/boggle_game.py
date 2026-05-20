import os
import random

try:
    import tkinter as tk
except ImportError:
    tk = None

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WORDS_PATH = os.path.join(BASE_DIR, "words.txt")

DEFAULT_WORDS = {
    "HOUSE", "KNIGHTS", "CASTLE", "SHE", "HE", "HIS", "HER", "HIT",
    "SUN", "MOON", "STAR", "GAME", "WORD", "BOGGLE", "PLAY", "SCORE",
    "RANDOM", "GRID", "TEST", "CODE", "PYTHON", "BOARD", "FUN",
    "LOGIC", "QUIZ", "TIME", "EXIT", "QUIT", "WORDY", "MAZE",
    "CAMP", "DICE", "LION", "FISH", "TREE", "RAIN", "SNOW"
}

words = set()


def load_words():
    global words
    if os.path.isfile(WORDS_PATH):
        with open(WORDS_PATH, encoding="utf-8") as f:
            words = {line.strip().upper() for line in f if line.strip().isalpha()}
        if not words:
            print(f"Warning: {WORDS_PATH} is empty. Using default word list.")
            words = set(DEFAULT_WORDS)
    else:
        print(f"Warning: words.txt not found at {WORDS_PATH}. Using default word list.")
        words = set(DEFAULT_WORDS)


load_words()


def create_board():
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    board = [[], [], [], []]
    for y in range(4):
        for x in range(4):
            i = random.choice(alphabet)
            board[y].append(i)
            alphabet = alphabet.replace(i, "")
    return board


def locate_letter(word, Board):
    if not word or not word[0].isalpha():
        return None
    for y in range(len(Board)):
        for x in range(len(Board[y])):
            if Board[y][x] == word[0]:
                return [x, y]
    return None


def neighbouring_letters(First, Board, word):
    if First is None:
        return False
    x, y = First
    positions = [(x, y)]
    for i in range(1, len(word)):
        next_letter = word[i]
        valid = False
        candidates = [
            (x, y - 1),
            (x, y + 1),
            (x - 1, y),
            (x + 1, y),
            (x - 1, y - 1),
            (x + 1, y - 1),
            (x - 1, y + 1),
            (x + 1, y + 1),
        ]
        for nx, ny in candidates:
            if 0 <= ny < 4 and 0 <= nx < 4 and Board[ny][nx] == next_letter and (nx, ny) not in positions:
                x, y = nx, ny
                valid = True
                break
        if not valid:
            return False
        positions.append((x, y))
    return True


def valid(word):
    return len(word) >= 2 and word in words


def word_list(word):
    if word in Used_words:
        print("Already used")
        return False
    Used_words.append(word)
    return True


def score(word):
    if len(word) == 2:
        return 1
    if len(word) == 3:
        return 2
    if len(word) == 4:
        return 5
    if len(word) == 5:
        return 7
    if len(word) >= 6:
        return 10
    return 0


def check_word(word, board):
    if word == "":
        return False, "Enter a word."
    if not word.isalpha():
        return False, "Use letters only."
    if len(word) < 2:
        return False, "Words must be at least 2 letters."
    if word in Used_words:
        return False, "Already used."
    if word not in words:
        return False, "Word not in word list."
    first = locate_letter(word, board)
    if first is None:
        return False, "Word cannot start on the board."
    if not neighbouring_letters(first, board, word):
        return False, "Word cannot be formed on the board."
    return True, "Valid!"


Board = create_board()
total = 0
Used_words = []
Used_scores = []


def run_console():
    global Board, total, Used_words, Used_scores
    Board = create_board()
    total = 0
    Used_words = []
    Used_scores = []

    print("Boggle board:")
    for row in Board:
        print(" ".join(row))
    print("Enter words using the board letters. Type QUIT to exit.")

    while True:
        word = input("Word: ").strip().upper()
        if word == "":
            continue
        if word == "QUIT":
            break
        ok, reason = check_word(word, Board)
        if ok:
            word_score = score(word)
            Used_scores.append(word_score)
            total += word_score
            print(f"Valid! +{word_score} points. Total: {total}")
        else:
            print(reason)
    print(f"Game over. Final score: {total}")


def run_gui():
    global Board, total, Used_words, Used_scores
    root = tk.Tk()
    root.title("Boggle")
    board_frame = tk.Frame(root)
    board_frame.pack()

    board_labels = []
    for y in range(4):
        row = []
        for x in range(4):
            label = tk.Label(board_frame, text=Board[y][x], font=("Arial", 18), width=3, height=2, relief="solid")
            label.grid(row=y, column=x, padx=2, pady=2)
            row.append(label)
        board_labels.append(row)

    entry = tk.Entry(root, font=("Arial", 14))
    entry.pack(pady=5)

    message = tk.Label(root, text="")
    message.pack()

    score_label = tk.Label(root, text="Score: 0")
    score_label.pack()

    used_label = tk.Label(root, text="Used words:")
    used_label.pack()

    def new_game():
        nonlocal board_labels
        global Board, total, Used_words, Used_scores
        Board = create_board()
        total = 0
        Used_words = []
        Used_scores = []
        for y in range(4):
            for x in range(4):
                board_labels[y][x].config(text=Board[y][x])
        score_label.config(text="Score: 0")
        used_label.config(text="Used words:")
        message.config(text="")

    def submit_word():
        global total
        word = entry.get().strip().upper()
        entry.delete(0, tk.END)
        if word == "":
            return
        ok, reason = check_word(word, Board)
        if ok:
            word_score = score(word)
            Used_scores.append(word_score)
            total += word_score
            score_label.config(text=f"Score: {total}")
            used_text = ", ".join(f"{Used_words[i]} = {Used_scores[i]}" for i in range(len(Used_words)))
            used_label.config(text="Used words: " + used_text)
            message.config(text=f"Valid! +{word_score} points", fg="green")
        else:
            message.config(text=reason, fg="red")

    def end_game():
        root.destroy()

    tk.Button(root, text="Submit", command=submit_word).pack()
    tk.Button(root, text="New Game", command=new_game).pack(pady=5)
    tk.Button(root, text="End Game", command=end_game).pack(pady=6)
    root.mainloop()


def main():
    if tk is not None:
        try:
            run_gui()
            return
        except Exception as e:
            print("GUI unavailable. Falling back to console mode.")
            print(e)
    else:
        print("Tkinter not installed. Running in console mode.")
    run_console()


if __name__ == "__main__":
    main()
