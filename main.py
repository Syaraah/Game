import random
import time

def level_game():
    print("\nPlease select the difficulty level:")
    print("1. Easy (10 chances)")
    print("2. Medium (5 chances)")
    print("3. Hard (3 chances)")
    
    while True:
        choice = input("Enter your choice: ")
        
        if choice == "1":
            return "Easy", 10
        elif choice == "2":
            return "Medium", 5
        elif choice == "3":
            return "Hard", 3
        else:
            print("Not valid, please try again!")


def main():
    high_score = {}
    
    while True:
        print("==============================================.")
        print("==== Welcome to the Number Guessing Game! ====.")
        print("==============================================")
        print("I'm thinking of a number between 1 and 100.")
        print("You have 5 chances to guess the correct number")
        
        level, chance = level_game()
        
        secret_number = random.randint(1, 100)
        
        print(f"\nGreat! You have selected the {level} difficulty level.")
        print("Let's start the game!")
        
        test = 0
        start_time = time.time()
        
        while chance > 0:
            try:
                guess = int(input("\nEnter your guess: "))
            except ValueError:
                print("Enter the valid number!")
                continue
            
            test += 1
            chance -= 1
            
            if guess == secret_number:
                finish_time = time.time()
                duration = round(finish_time - start_time, 20)
                
                print(
                    f"\nCongratulations! You guessed the correct number in {test} attempts")
                print(f"Time required: {duration}s")
                
                #
                if level not in high_score or test < high_score[level]:
                    high_score[level] = test
                    print("The new high score")
                    
                break
            
            elif guess > secret_number:
                print(f"Incorrect! The number is less then {guess}.")
            else:
                print(f"Incorrect! The number is greater then {guess}.")
            if chance > 0:
                print(f"Kesempatan tersisa: {chance}")
        
        else:
            print("\nGame Over!")
            print(f"The correct number is {secret_number}")
            
        if high_score:
            print("\n====== HIGH SCORE ======")
            for lvl, score in high_score.items():
                print(f"{lvl}: {score} test")                       
         
        play_again = input("\nApakah ingin bermain lagi? (y/n): ").lower()
        if play_again != "y":
            print("\nThank you for your plating!")
            break
        
if __name__ == "__main__":
    main()                
