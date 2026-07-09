from connect4_basics_lists import *
from connect4_winPrediction import *


def connect4ComputerUi():

    flag = False
    #while loop for making board
    while flag == False:

        rows = isValidInt("Enter the number of rows you need for your board. It cannot be less than 4: ")
        columns = isValidInt("Enter the number of columns you need for your board. It cannot be less than 4: ")

        if rows < 4 or columns < 4:
            print("Invalid. Rows and Columns both need to be more than 4")
        else:
            flag = True
    
    board = generateBoard(rows, columns)
    printBoard(board)

    playerToken = "1"
    computerToken = "2"

    #while loop for player and computer turns
    flag2 = True
    while flag2 == True:

        playerTurn = isValidInt("Player 1, in which column do you want to place your token: ")
        board, isPlaced = placeToken(board, playerTurn - 1, playerToken)

        while isPlaced == False:
            print("Invalid column, try again")
            playerTurn = isValidInt("Player 1, in which column do you want to place your token: ")
            board, isPlaced = placeToken(board, playerTurn - 1, playerToken)

        printBoard(board)

        if checkGameWin(board) == True:
            print("Player 1 won the game!")
            break

        if checkGameDraw(board) == True:
            print("Game Drawn")
            break

        computerTurn = findBestComputerColumn(board, computerToken, playerToken)
        board, isPlaced = placeToken(board, computerTurn, computerToken)

        print("Computer placed token in column " + str(computerTurn + 1))
        printBoard(board)

        if checkGameWin(board) == True:
            print("Computer won the game!")
            break

        if checkGameDraw(board) == True:
            print("Game Drawn")
            break


connect4ComputerUi()
