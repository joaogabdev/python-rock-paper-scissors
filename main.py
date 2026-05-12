from random import randint

print("Welcome to Jokenpô!")
opcoes = ["Rock", "Paper", "Scissors"]
jogador = int(input("Choose your option: 0 - Rock, 1 - Paper, 2 - Scissors: "))
if jogador < 0 or jogador > 2:
    print("Invalid option! Please choose an option between 0 and 2.")
else:
    computador = randint(0, 2)
    print(f"You chose: {opcoes[jogador]}")
    print(f"The computer chose: {opcoes[computador]}")

    if jogador == computador:
        print("It's a tie!")
    elif (jogador == 0 and computador == 2) or (jogador == 1 and computador == 0) or (jogador == 2 and computador == 1):
        print("Congratulations! You won!")
    else:
        print("Too bad! The computer won!")
