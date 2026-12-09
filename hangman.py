
import random

# სიტყვების კატეგორიები
categories = {
    "1": {
        "name": "Python",
        "words": ["variables", "object", "string", "function"]
    },
    "2": {
        "name": "მონაცემთა სტრუქტურები",
        "words": ["list", "dictionary", "tuple", "set"]
    },
    "3": {
        "name": "პროგრამირება",
        "words": ["computer", "program", "keyboard", "software"]
    }
}


# მოთამაშეების სახელების შეყვანა
def get_player_name(number):
    while True:
        name = input(
            f"შეიყვანე {number} მოთამაშის სახელი: "
        ).strip()

        if name:
            return name

        print("სახელი არ შეიძლება იყოს ცარიელი!")


player1 = get_player_name("პირველი")
player2 = get_player_name("მეორე")

# მოთამაშეების საწყისი ქულები
score1 = 0
score2 = 0


# კაცუნას ნახატის ეტაპები
hangman = [
    """
       +---+
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """
]


# თამაშის დაწყება
print("\nმოგესალმებით Hangman-ის თამაშში!")
print(f"მოთამაშეები: {player1} და {player2}")


# თამაშის რაუნდები
while True:

    # კატეგორიის არჩევა
    print("\nაირჩიეთ სიტყვების კატეგორია:")

    for key, category in categories.items():
        print(f"{key} - {category['name']}")

    # ვამოწმებთ კატეგორიის სწორ არჩევანს
    while True:
        choice = input("შეიყვანე კატეგორიის ნომერი: ").strip()

        if choice in categories:
            break

        print("არასწორი არჩევანია! სცადე თავიდან.")

    # არჩეული კატეგორიიდან შემთხვევითი სიტყვის არჩევა
    random_word = random.choice(categories[choice]["words"])

    # სიტყვის ასოების დამალვა
    display_word = ["_"] * len(random_word)

    # შეცდომების მთვლელი
    mistakes = 0
    max_mistakes = 6

    # უკვე გამოყენებული ასოების სია
    used_letters = []

    # მოთამაშეების რიგითობის შემთხვევითი არევა
    turn_order = [1, 2]
    random.shuffle(turn_order)

    turn_index = 0
    current_player = turn_order[turn_index]
    last_player = None

    print("\nახალი რაუნდი დაიწყო!")

    if current_player == 1:
        print(f"პირველი იწყებს: {player1}")
    else:
        print(f"პირველი იწყებს: {player2}")

    print(" ".join(display_word))

    # რაუნდი გრძელდება სიტყვის გამოცნობამდე ან 6 შეცდომამდე
    while "_" in display_word and mistakes < max_mistakes:

        # ვადგენთ, რომელი მოთამაშის ჯერია
        if current_player == 1:
            player_name = player1
        else:
            player_name = player2

        print(f"\nახლა თამაშობს: {player_name}")

        # მოთამაშისგან ასოს მიღება
        guess = input("გამოიცანი ერთი ასო: ").strip().lower()

        # შეყვანის შემოწმება
        if len(guess) != 1 or not (
            guess.isascii() and guess.isalpha()
        ):
            print("შეიყვანე მხოლოდ ერთი ლათინური ასო!")
            continue

        # უკვე გამოყენებული ასოს შემოწმება
        if guess in used_letters:
            print("ეს ასო უკვე გამოყენებულია!")
            continue

        used_letters.append(guess)

        # ვინ გააკეთა ბოლო მცდელობა
        last_player = current_player

        # სწორი პასუხის შემოწმება
        if guess in random_word:
            print("სწორია! +10 ქულა")

            # შესაბამისი ასოების გამოჩენა
            for index, letter in enumerate(random_word):
                if letter == guess:
                    display_word[index] = letter

            # ქულების დამატება
            if current_player == 1:
                score1 += 10
            else:
                score2 += 10

        else:
            print("არასწორია!")
            mistakes += 1

        # სიტყვის განახლებული ჩვენება
        print("\nსიტყვა:", " ".join(display_word))

        # კაცუნას ნახატის ჩვენება
        print(hangman[mistakes])

        # მიმდინარე ქულების ჩვენება
        print(f"{player1}: {score1} ქულა")
        print(f"{player2}: {score2} ქულა")

        # მოთამაშეების მონაცვლეობა
        turn_index = (turn_index + 1) % 2
        current_player = turn_order[turn_index]

    # რაუნდის გამარჯვებულის განსაზღვრა
    if "_" not in display_word:
        print("\nგილოცავ! სიტყვა გამოიცანით!")

        if last_player == 1:
            round_winner = player1
        else:
            round_winner = player2

        print(f"🏆 ამ რაუნდის გამარჯვებულია: {round_winner}!")

    else:
        print("\nსამწუხაროდ, სიტყვა ვერ გამოიცანით!")
        print("ამ რაუნდში გამარჯვებული არ გამოვლინდა.")

    print(f"სწორი სიტყვა იყო: {random_word}")

    # შემდეგი რაუნდის დაწყების არჩევანი
    while True:
        again = input(
            "\nგსურთ კიდევ თამაში? (კი/არა): "
        ).strip().lower()

        if again in ("კი", "yes"):
            break

        elif again in ("არა", "no"):
            break

        else:
            print("გთხოვ, შეიყვანე კი ან არა!")

    if again in ("არა", "no"):
        break


# საბოლოო შედეგები
print("\n===== თამაშის საბოლოო შედეგები =====")
print(f"{player1}: {score1} ქულა")
print(f"{player2}: {score2} ქულა")


# საბოლოო გამარჯვებულის განსაზღვრა
if score1 > score2:
    print(f"\n🏆 თამაშის საბოლოო გამარჯვებულია {player1}!")

elif score2 > score1:
    print(f"\n🏆 თამაშის საბოლოო გამარჯვებულია {player2}!")

else:
    print("\nთამაში ფრედ დასრულდა!")

print("\nმადლობა თამაშისთვის!")
