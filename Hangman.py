from wordlist import words
import random
hangman = {0: ("       ",
               "       ",
               "       "),

           1: ("   o   ",
               "       ",
               "       "),

           2: ("   o   ",
               "   |   ",
               "       "),

           3: ("   o   ",
               "  /|   ",
               "       "),

           4: ("   o   ",
               "  /|\\ ",
               "       "),

           5: ("   o   ",
               "  /|\\ ",
               "  /    "),

           6: ("   o   ",
               "  /|\\ ",
               "  / \\ ")}
def disp_man(wrong_guess):
    print("***************")
    for line in hangman[wrong_guess]:
        print(line)
    print("***************\n")
def disp_hint(hinted):
    print(" ".join(hinted))
def disp_ans(answer):
    print(" ".join(answer))
def main():
    answer = random.choice(words)
    hinted = ['_'] * len(answer)
    wrong_guess = 0
    guessed = set()
    running = True
    while running:
        disp_man(wrong_guess)
        disp_hint(hinted)
        user = input("Enter your Guessed Letter: ").lower()
        if len(user) != 1 or not user.isalpha():
            print("Invalid Input!")
            continue
        if user in guessed:
            print(f"{user}: Already Guessed!")
            continue
        guessed.add(user)

        if user in answer:
            for i in range(len(answer)):
                if answer[i] == user:
                    hinted[i] = user
        else:
            wrong_guess +=1

        if '_' not in hinted:
            disp_man(wrong_guess)
            print(f"Number of Wrong Guesses: {wrong_guess}")
            disp_ans(answer)
            print("You Won!")
            running = False
        elif wrong_guess >= len(hangman)-1:
            disp_man(wrong_guess)
            disp_ans(answer)
            print("You lose!")
            running = False


if __name__ == '__main__':
    main()