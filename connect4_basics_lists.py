"""
>>> generateBoard(2,3)
[['_', '_', '_'], ['_', '_', '_']]

>>> generateBoard(4,4)
[['_', '_', '_', '_'], ['_', '_', '_', '_'], ['_', '_', '_', '_'], ['_', '_', '_', '_']]

>>> board = [['1', '1', '1', '1'], ['_', '_', '_', '_'], ['_', '_', '_', '_'], ['_', '_', '_', '_']]
>>> checkHorizontal(board)
True

>>> checkGameWin(board)
True

>>> board = [['1', '1', '_', '1'], ['_', '_', '_', '_'], ['_', '_', '_', '_'], ['_', '_', '_', '_']]
>>> checkHorizontal(board)
False

>>> board = [['1', '_', '_', '_'], ['1', '_', '_', '_'], ['1', '_', '_', '_'], ['1', '_', '_', '_']]
>>> checkVertical(board)
True

>>> board = [['1', '_', '_', '_'], ['_', '1', '_', '_'], ['_', '1', '_', '_'], ['1', '_', '_', '_']]
>>> checkVertical(board)
False

>>> checkGameWin(board)
False

>>> board = [['1', '_', '_', '_'], ['_', '1', '_', '_'], ['_', '_', '1', '_'], ['_', '_', '_', '1']]
>>> checkDiagonal(board)
True

>>> board = [['_', '_', '_', '1'], ['_', '_', '1', '_'], ['_', '1', '_', '_'], ['1', '_', '_', '_']]
>>> checkDiagonal(board)
True

>>> board = generateBoard(4,4)
>>> placeToken(board, 0, "1")[1]
True

>>> board
[['_', '_', '_', '_'], ['_', '_', '_', '_'], ['_', '_', '_', '_'], ['1', '_', '_', '_']]

>>> board = [['1', '2'], ['1', '2']]
>>> checkGameDraw(board)
True
"""





# final project for cmsc-105, we are making connect-4

def generateBoard(rows : int, columns : int) -> list[list[str]]:

    board : list[list[str]] = []

    for i in range(rows):
        row : list[str] = []
        for j in range(columns):
            row.append("_")
        board.append(row)

    return board

def printBoard(board : list[list[str]]) -> str:
    for row in board:
        print(" ".join(row)) #learnt from python.org

def checkHorizontal(board : list[list[str]]) -> bool:

    rows = len(board)
    columns = len(board[0])

    for i in range(rows):
        for j in range(columns - 3):
            token = board[i][j]

            if token != "_":
                if board[i][j+1] == token and board[i][j+2] == token and board[i][j+3] == token:
                    return True
            
    return False

def checkVertical(board : list[list[str]]) -> bool:

    rows = len(board)
    columns = len(board[0])

    for c in range(columns):
        for r in range(rows - 3):
            token = board[r][c]
            
            if token != "_":
                if board[r+1][c] == token and board[r+2][c] == token and board[r+3][c] == token:
                    return True
            
    return False

def checkDiagonal(board : list[list[str]]) -> bool:

    rows = len(board)
    columns = len(board[0])

    # checking diagonal going up and left

    for r in range(rows - 3):
        for c in range(columns- 3):
            token = board[r][c]

            if token != "_":
                if board[r+1][c+1] == token and board[r+2][c+2] == token and board[r+3][c+3] == token:
                    return True
    
    # checking diagonal going up and right

    for r in range(rows - 3):
        for c in range(3, columns):
            token = board[r][c]

            if token != "_":
                if board[r+1][c-1] == token and board[r+2][c-2] == token and board[r+3][c-3] == token:
                    return True
                
    return False

def checkGameWin(board : list[list[str]]) -> bool:
    return True if (checkHorizontal(board) or checkVertical(board) or checkDiagonal(board)) else False

def placeToken(board : list[list[str]], column : int, token : str) -> tuple[list[list[str]], bool]:

    rows = len(board)
    
    if column < len(board[0]) and column >= 0:
        for r in range(rows - 1, -1, -1): #learnt about steps from python.org
            if board[r][column] == "_":
                board[r][column] = token
                return board, True
        
    return board, False

def checkGameDraw(board : list[list[str]]) -> bool:

    for row in board:
        if "_" in row:
            return False
        
    return True

def isValidInt(question : str) -> int:

    userInput = input(question)

    while userInput.isdigit() == False:
        print("Invalid input. ")
        userInput = input(question)

    return int(userInput)




#############################################################################################
# The following gets the DocTest system to check test cases in the documentation comments.  #                #
#############################################################################################

if __name__ == "__main__":
    import doctest
    result = doctest.testmod()
    if result[0] == 0:
        print("Congratulations! You have passed all "+str(result[1])+" tests in "+__file__.split("/")[-1])
    else:
        print("Rats!")