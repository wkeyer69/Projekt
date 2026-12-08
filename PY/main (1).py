
import random


def roll():
    min_value = 1
    max_value = 6
    roll = random.randint(min_value, max_value)

    return roll

def word(roll_value):
    if roll_value == 2:
        player_word = ["pretty", "ugly"]
    if roll_value == 3:
        player_word = ["pretty", "ugly", "run"]
    if roll_value == 4:
        player_word = ["pretty", "ugly", "run", "kartul"]
    if roll_value == 5:
        player_word = ["pretty", "ugly", "run", "kartul", "pibu"]
    if roll_value == 6:
        player_word = ["pretty", "ugly", "run", "kartul", "omg", "amazing"]
    return player_word


def madlib(player_word):
    num = roll()
    if num == 2:
        with open("text.txt", "r") as file:
            story = file.read()
            potential_score = 2
    elif num == 3:
        with open("text2.txt", "r") as file:
            story = file.read()
            potential_score = 3
    elif num == 4:
        with open("text3.txt", "r") as file:
            story = file.read()
            potential_score = 4
    elif num == 5:
        with open("text4.txt", "r") as file:
            story = file.read()
            potential_score = 5
    elif num == 6:
        with open("text5.txt", "r") as file:
            story = file.read()
            potential_score = 6

        
    words = []
    target = -1

    start_of_word = "<"
    end_of_word = ">"
    
    for i, char in enumerate(story):
        if char == start_of_word:
            target = i

        if char == end_of_word and target != -1:
            word = story[target: i + 1]
            words.append(word) 
            target = -1

    anwsers = {}
    count = 0 
    if len(player_word) >= len(words):
        score = potential_score
        for word in words: 
            if count <= len(player_word):
                anwser = player_word[count]
                count += 1
                anwsers[word] = anwser 
        for word in words: 
            story = story.replace(word, anwsers[word])
        print(story)
        return score
    else:
        print("not enough words for story")
        return 0
    
def main():
    while True:
        players = input("Enter the number of players (2 - 4): ")
        if players.isdigit():
            players = int(players)
            if 2 <= players <= 4:
                break
            else:
                print("Must be between 2 - 4 players.")
        else:
            print("Invalid, try again.")



    max_score = 10
    player_scores = [0 for _ in range(players)]

    while max(player_scores) < max_score:
        for player_idx in range(players):
            print("\nPlayer number", player_idx + 1, "turn has just started!")
            print("Your total score is:", player_scores[player_idx], "\n")
            current_score = 0

            while True:
                should_roll = input("Would you like to roll (y)? ")
                if should_roll.lower() != "y":
                    break

                value = roll()
                if value == 1:
                    print("You rolled a 1! Turn done!")
                    current_score = 0
                    break
                else:
                    
                    print("You rolled a:", value)
                    word_player = word(value)
                    score = madlib(word_player)
                    if score == 0:
                        break
                    else:
                        current_score += score
                print("Your score is:", current_score)

            player_scores[player_idx] += current_score
            print("Your total score is:", player_scores[player_idx])

    max_score = max(player_scores)
    winning_idx = player_scores.index(max_score)
    print("Player number", winning_idx + 1,
        "is the winner with a score of:", max_score)


main()