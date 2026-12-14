from src.score import score
from src.help import tips, leacked



def init() -> None:
    global password # init password globaly, I don't want to go through bug hell...
    password = input("Enter a password: ")



def main() -> None:
    checker = score(password)
    strength: list = checker.calcHRS()
    print(f"Your password got a score of: {strength[0]}...")

    strength: str = str(strength[1])
    if strength == "Weak": print("This password is weak. To make it strong:")
    elif strength == "Medium": print("Decent, but not strong yet. To improve it:")
    if strength == "Strong": 
        print("Great job! This is a strong password. Use it only for one account.")

    else:
        for tip in tips(password).main():
            print("-", tip)


    # print out amount of times leacked
    print("")
    leaks = leacked(password).main()
    if leaks is None:
        print("Could not check the leaked password database. Check your internet.")

    elif leaks > 0:
        print(f"WARNING: This password appeared in {leaks} known data leaks. Do not use it!")

    else:
        print("Good news: this password was not found in known data leaks.")



if __name__ == "__main__":
    init()
    main()