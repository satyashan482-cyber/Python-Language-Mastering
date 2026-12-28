# ChatGPT code
'''

def game():
    # Example: the game returns the player's score
    return int(input("Enter your score: "))

score = game()

with open("High-score.txt", "r") as f:
    content = f.read()

if content.strip() == "":
    high_score = 0
else:
    high_score = int(content)

if score > high_score:
    with open("High-score.txt", "w") as f:
        f.write(str(score))
    print("Congratulations! You made a new high score!")
else:
    print("Your score did not break the high score.")

print("Your score:", score)
'''

# Harry Guru's Code

import random

def game():
    print("You are playing the Game ...")
    score = random.randint(1 , 1000)
    
    # Fetch the Highscore
    with open("High-score.txt") as f :
        highscore = f.read()
        if (highscore != ""):
            highscore = int(highscore)

        else :
            highscore = 0
    
    print(f"Your score : {score}")
    if (score > highscore):
        # write this high score to the file.
        with open("High-score.txt" , "w") as f :
            f.write(str(score))

    return score
game()