import random
user = int(input("What do you choose? Type 0 for Rock, 1 for Paper and 2 for Scissor."))
computer = random.randint(0,2)

if user == 0:
    print("You choose Rock")
    print(''' _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
      ''')
elif user == 1:
    print("You choose Paper")
    print('''  _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
      ''')
elif user == 2:
    print("You choose scissor")
    print('''    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
      ''')

if computer == 0:
    print("Computer choose Rock")
    print(''' _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
      ''')
elif computer == 1:
    print("Computer choose Paper")
    print('''  _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
      ''')
elif computer == 2:
    print("Computer choose scissor")
    print('''    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
      ''')

if user == computer:
    print("It's Draw!")
elif (computer == 0 and user == 1) or (computer == 1 and user == 2) or (computer == 2 and user == 0):
    print("You Win!")
else:
    print("Computer Win!")