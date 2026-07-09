from connect4_basics_lists import *

def connect4Ui():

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

    #while loop for player1 and player2 turns
    flag2 = True
    while flag2 == True:

        playerOneTurn = isValidInt("Player 1, in which column do you want to place your token: ")
        board, isPlaced = placeToken(board, playerOneTurn - 1, "1")

        while isPlaced == False:
            print("Invalid column, try again")
            playerOneTurn = isValidInt("Player 1, in which column do you want to place your token: ")
            board, isPlaced = placeToken(board, playerOneTurn - 1, "1")

        printBoard(board)

        if checkGameWin(board) == True:
            print("Player 1 won the game!")
            break

        if checkGameDraw(board) == True:
            print("Game Drawn")
            break

        playerTwoTurn = isValidInt("Player 2, in which column do you want to place your token: ")
        board, isPlaced = placeToken(board, playerTwoTurn - 1, "2")
        

        while isPlaced == False:
            print("Invalid column, try again")
            playerTwoTurn = isValidInt("Player 2, in which column do you want to place your token: ")
            board, isPlaced = placeToken(board, playerTwoTurn - 1, "2")

        printBoard(board)

        if checkGameWin(board) == True:
            print("Player 2 won the game!")
            break

        if checkGameDraw(board) == True:
            print("Game Drawn")
            break

connect4Ui()