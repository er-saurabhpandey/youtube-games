
import random 

options = ['rock', 'paper', 'scissors']

user_score = 0 
computer_score = 0 
round_number = 1

print('🎮 Welcome to Rock Paper Scissors Game 🎮') 

while True:
    print(f"\n --- Round {round_number} ---") 
    print('Choices: rock | paper | scissors') 
    user_choice = input('Enter your choice ').lower()  # user choice will be stored here
    if user_choice not in options:
        print('❌ invalid choice! Try Again')
    computer_choice = random.choice(options) # computer choice will be stored here
    print(f"You chose :{user_choice}")
    print(f"computer chose :{computer_choice}") 
    
    if(user_choice ==  computer_choice):
        print("🤝Its a tie")
    elif(
        (user_choice == 'rock' and computer_choice == 'scissors') or (user_choice == 'paper' and computer_choice == 'rock') or (user_choice == 'scissors' and computer_choice == 'paper')):
        print("🎉You Win this round")
        user_score = user_score + 1
    else:
        print('😒computer wins this round')
        computer_score += 1 
    print(f"Score ➡️ You:{user_score}  | Computer : {computer_score} ") 

        # user wants to play again  
    play_again = input("Do You want to play again (yes/no) ").lower()
    if play_again != 'yes' :
        print('game over')
        break 
        
    round_number +=1 
        
print("\n final score")
print(f" You :{user_score} ")
print(f" computer :{computer_score} ")

if user_score > computer_score:
    print("🎉 congratulations! you won the game  ")
elif user_score < computer_score:
    print("computer won the game")
else: 
    print("it's a tie")
    