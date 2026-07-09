from connect4_basics_lists import *



###########################################3
#
#  THIS FILE IS FOR HELPING THE COMPUTER MAKE BETTER MOVES
#  IT CHECKS FOR WINS, BLOCKS, AND GOOD COLUMNS TO PLAY
#
####################################################

def copyBoard(board : list[list[str]]) -> list[list[str]]:

    newBoard : list[list[str]] = []

    for row in board:
        newRow : list[str] = []
        for token in row:
            newRow.append(token)
        newBoard.append(newRow)

    return newBoard


def isPlayable(board, row, column) -> bool:

    rows = len(board)
    columns = len(board[0])

    if row < 0 or row >= rows:
        return False
    
    if column < 0 or column >= columns:
        return False

    return (board[row][column] == "_" and (row == (rows-1) or board[row+1][column] != "_"))


def getPlayableRow(board : list[list[str]], column : int) -> int:

    rows = len(board)
    columns = len(board[0])

    if column < 0 or column >= columns:
        return -1

    for r in range(rows - 1, -1, -1):
        if board[r][column] == "_":
            return r
    
    return -1


def getValidColumns(board : list[list[str]]) -> list[int]:

    validColumns : list[int] = []
    columns = len(board[0])

    for c in range(columns):
        if getPlayableRow(board, c) != -1:
            validColumns.append(c)

    return validColumns


def checkIfMoveWins(board : list[list[str]], column : int, token : str) -> bool:

    testBoard = copyBoard(board)
    testBoard, isPlaced = placeToken(testBoard, column, token)

    if isPlaced == False:
        return False
    
    return checkGameWin(testBoard)


def findWinningColumn(board : list[list[str]], token : str) -> int:

    validColumns = getValidColumns(board)

    for column in validColumns:
        if checkIfMoveWins(board, column, token) == True:
            return column
        
    return -1


def findBlockingColumn(board : list[list[str]], playerToken : str) -> int:

    return findWinningColumn(board, playerToken)


def check3Consecutive(board : list[list[str]]) -> str: #"1" or "2"

    if findWinningColumn(board, "1") != -1:
        return ("1")
    
    if findWinningColumn(board, "2") != -1:
        return ("2")
    
    return ("N/A")


def check2Consecutive(board : list[list[str]]) -> str: #"1" or "2"

    rows = len(board)
    columns = len(board[0])

    #checking horizontally

    for i in range(rows):
        for j in range(columns - 1):
            token = board[i][j]

            if token != "_":
                if board[i][j+1] == token:
                    return (token)
                
    #checking vertically

    for c in range(columns):
        for r in range(rows - 1):
            token = board[r][c]
            
            if token != "_":
                if board[r+1][c] == token:
                    return (token)
                
    #checking diagonal going down and right

    for r in range(rows - 1):
        for c in range(columns - 1):
            token = board[r][c]

            if token != "_":
                if board[r+1][c+1] == token:
                    return (token)
                
    #checking diagonal going down and left

    for r in range(rows - 1):
        for c in range(1, columns):
            token = board[r][c]

            if token != "_":
                if board[r+1][c-1] == token:
                    return (token)
            
    return ("N/A")


def findMiddleColumn(board : list[list[str]]) -> int:

    columns = len(board[0])
    middle = columns // 2

    if getPlayableRow(board, middle) != -1:
        return middle
    
    return -1


def findFirstOpenColumn(board : list[list[str]]) -> int:

    validColumns = getValidColumns(board)

    if len(validColumns) == 0:
        return -1
    
    return validColumns[0]


def findSetUpColumn(board : list[list[str]], token : str) -> int:

    validColumns = getValidColumns(board)

    for column in validColumns:
        testBoard = copyBoard(board)
        testBoard, isPlaced = placeToken(testBoard, column, token)

        if isPlaced == True:
            if check3Consecutive(testBoard) == token:
                return column
            
    return -1


def findBestComputerColumn(board : list[list[str]], computerToken : str, playerToken : str) -> int:

    winningColumn = findWinningColumn(board, computerToken)

    if winningColumn != -1:
        return winningColumn
    
    blockingColumn = findBlockingColumn(board, playerToken)

    if blockingColumn != -1:
        return blockingColumn
    
    setUpColumn = findSetUpColumn(board, computerToken)

    if setUpColumn != -1:
        return setUpColumn
    
    middleColumn = findMiddleColumn(board)

    if middleColumn != -1:
        return middleColumn
    
    return findFirstOpenColumn(board)
