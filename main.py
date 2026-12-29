from definiciones import *

board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]]

### ETAPA 1 - The Foundation

def valid_position (pos):

    """
    Dadas una posicion devuelve si esta dentro del tablero

    PRE: True

    Args:
        pos (position): La posicion que quiero comprobar.

    Returns:
        True si la posicion esta en el tablero y False si no.
    """

    validPosition : bool = True

    if (pos[0] < 0) or (pos[0] > 8):
        validPosition = False
    if (pos[1] < 0) or (pos[1] > 8):
        validPosition = False

    return validPosition

## Ejercicio 3

# Funciona (cambiar nombres)
def change_number (board, number: int, pos: Position):

    """
    Dadas unas cordenadas y un numero x, pone x en la posicion especifica del tablero

    PRE: True

    Args:
        b (board): El tablero del sudoku.
        n (number): El numero que quiero introducir.
        pos (position): La posicion en la que quiero poner el numero.

    Returns:
        El tablero con el nuevo numero en la posicion dada.
    """

    for line in range(len(board)):
        if line == pos[0]:
            for place in range(len(board[line])):
                if place == pos[1]:
                    board[line][place] = number

    return board

# Funciona (cambiar nombres)
def ask_number (board, pos: Position):

    """
    Dadas unas cordenadas, busca el numero de esa cordinada especifica del tablero.

    PRE: True

    Args:
        b (board): El tablero del sudoku.
        pos (position): La posicion en la que quiero poner el numero.

    Returns:
        El numero de la posicion dada.
    """

    askedNumber : int = 0

    for line in range(len(board)):
            if line == pos[0]:
                for place in range(len(board[line])):
                    if place == pos[1]:
                        askedNumber = board[line][place]
                        
    return askedNumber

## Ejercicio 4

# Funciona (cambiar nombres)
def empty_cell (board, pos: Position) -> bool:  

    """
    Dadas unas cordenadas, nos dice si esta vacia la casilla o no.

    PRE: True

    Args:
        b (board): El tablero del sudoku.
        pos (position): La posicion en la que quiero chequear.

    Returns:
        True si la casilla esta vacia y False si no lo esta.
    """

    emptyCell : bool = False

    for line in range(len(board)):
        if line == pos[0]:
            for place in range(len(board[line])):
                if place == pos[1]:
                    if board[line][place] == 0:
                        emptyCell = True

    return emptyCell

## Ejercicio 5

# Funciona (cambiar nombres)
def correct_board (board) -> bool:

    """
    Dado un tablero, te devuelve si es un tablero valido o no.

    PRE: True

    Args:
        b (board): El tablero del sudoku.

    Returns:
        True si valid_board y correct_values son verdaderas y False si alguna no lo es.
    """

    correctBoard : bool = True

    if valid_board(board) == False:
        correctBoard = False

    if correct_values(board) == False:
        correctBoard = False

    return correctBoard

# Funciona (cambiar nombres)
def valid_board (board) -> bool:

    """
    Dado un tablero, te devuelve si este es 9x9 

    PRE: True

    Args:
        b (board): El tablero del sudoku.

    Returns:
        True si el tablero esta bien formado y False si no lo esta.
    """

    validBoard : bool = True

    if len(board) != ALTO:
        validBoard = False
    
    for linea in board:
        if len(linea) != ANCHO:
            validBoard = False 

    return validBoard 

# Funciona (cambiar nombres)
def correct_values (board) -> bool:

    """
    Dadas un tablero, te responde si hay algun numero dentro que no esta entre 0-9.

    PRE: True

    Args:
        b (board): El tablero del sudoku.

    Returns:
        False si hay una casilla con un numero que no esta entre 0-9 y True si no la hay.
    """

    correctValue : bool = True

    for line in range(len(board)):
        for place in range(len(board[line])):

            square = board[line][place]
            assert int(square), f"The number in ({line},{place}) must be an int."

            if (square > 9) or (square < 0):
                        correctValue = False

    return correctValue


### ETAPA 2 - The Rules

## Ejercicio 6

# Funciona (cambiar nombres)
def row_available (board, number, pos: Position) -> bool:

    """
    Dado un tablero, un numero y una posicion, te devuelve si no hay un numero igual a n en la fila 
    de la posicion dada en el tablero.

    PRE: 
        b es un tablero bien formado y la fila de pos no esta completa.

    Args:
        b (board): El tablero del sudoku.
        n (number): El numero que se quiere poner
        pos (position): La posicion en donde se quiere poner el numero
        
    Returns:
        True si no hay un numero igual a n en la fila de pos.
    """   

    rowAvailable : bool = True

    for place in board[pos[0]]:
        if place == number:
            rowAvailable = False

    return rowAvailable

## Ejercicio 7

# Funciona (cambiar nombres)
def column_available (board, number, pos: Position) -> bool:

    """
    Dado un tablero, un numero y una posicion, te devuelve si no hay un numero igual a n en la 
    columna de la posicion dada en el tablero (contando la misma posicion).

    PRE: 
        b es un tablero bien formado y la columna de pos no esta completa.

    Args:
        b (board): El tablero del sudoku.
        n (number): El numero que se quiere poner
        pos (position): La posicion en donde se quiere poner el numero
        
    Returns:
        True si no hay un numero igual a n en la columna de pos.
    """   

    columnAvailable : bool = True

    for line in board:
        for place in range(len(line)):
            if place == pos[1]:
                if line[place] == number:
                    columnAvailable = False

    return columnAvailable

## Ejercicio 8

# Funciona (cambiar nombres)
def which_box (pos: Position):

    """
    Dada una posicion, te dara el numero de la caja en donde pertenece.

    PRE: TRUE

    Args:
        pos (position): La posicion que se quiere consultar
        
    Returns:
        El numero de la caja donde la posicion esta.
    """   

    boxNumber : int = 0

    assert valid_position (pos), "position must be in the board"

    if (pos[0] < 3) and (pos[1] < 3):
        boxNumber = 1
    elif ((pos[0] >= 3) and (pos[0] < 6)) and (pos[1] < 3):
        boxNumber = 2
    elif ((pos[0] >= 6) and (pos[0] < 9)) and (pos[1] < 3):
        boxNumber = 3

    elif (pos[0] < 3) and ((pos[1] >= 3) and (pos[1] < 6)):
        boxNumber = 4
    elif ((pos[0] >= 3) and (pos[0] < 6)) and ((pos[1] >= 3) and (pos[1] < 6)):
        boxNumber = 5
    elif ((pos[0] >= 6) and (pos[0] < 9)) and ((pos[1] >= 3) and (pos[1] < 6)):
        boxNumber = 6

    elif (pos[0] < 3) and ((pos[1] >= 6) and (pos[1] < 9)):
        boxNumber = 7
    elif ((pos[0] >= 3) and (pos[0] < 6)) and ((pos[1] >= 6) and (pos[1] < 9)):
        boxNumber = 8
    elif ((pos[0] >= 6) and (pos[0] < 9)) and ((pos[1] >= 6) and (pos[1] < 9)):
        boxNumber = 9

    return boxNumber

# Funciona (cambiar nombres)
def box_printer (board, box):

    """
    Dada un tablero y una caja, te dara la lista de numeros de la caja dada en el 
    tablero.

    PRE: TRUE

    Args:
        b (Board): El tablero del Sudoku
        box (Box): Numero de una caja (3x3) del tablero
        
    Returns:
        La lista de todos los numeros de la caja dada en el tablero.
    """   

    newBox = []

    for line in range(len(board)):
        for place in range(len(board[line])):

            indexSquare = (line, place)

            if which_box(indexSquare) == box:
                newBox.append(board[line][place])

    return newBox

# Funciona (cambiar nombres)
def box_available (board, number, pos: Position) -> bool:

    """
    Dado un tablero, un numero y una posicion, te devuelve si no hay un numero igual a n en la 
    caja de la posicion dada en el tablero.

    PRE: 
        b es un tablero bien formado y la caja de pos no esta completa.

    Args:
        b (board): El tablero del sudoku.
        n (number): El numero que se quiere poner
        pos (position): La posicion en donde se quiere poner el numero
        
    Returns:
        True si no hay un numero igual a n en la caja de pos.
    """       

    boxAvailable : bool = True

    box = box_printer (board, which_box(pos))

    for num in box:
        if number == num:
            boxAvailable = False

    return boxAvailable

## Ejercicio 9

# Funciona (cambiar nombres)
def valid_placement (board, number, pos: Position) -> bool:

    """
    Dado un tablero, un numero y una posicion, te devuelve si no hay un numero igual a n en la
    columna, fila o caja de la posicion.

    PRE: 
        b es un tablero bien formado y o la fila, o la caja o la columna no esta completa.

    Args:
        b (board): El tablero del sudoku.
        n (number): El numero que se quiere poner
        pos (position): La posicion en donde se quiere poner el numero
        
    Returns:
        True si no hay un numero igual a n ni en la caja, ni en la columna, ni en la fila de la 
        posicion.
    """           

    validPlacement : bool = True

    if not box_available (board, number, pos):
        validPlacement = False

    if not column_available (board, number, pos):
        validPlacement = False

    if not row_available (board, number, pos):
        validPlacement = False

    return validPlacement

## Ejercicio 10

# Funciona (cambiar nombres)
def row_checker (board, number, pos: Position) -> bool:

    """
    Dado un tablero, un numero y una posicion, te devuelve si no hay un numero igual a n en la 
    linea de la posicion dada en el tablero (sin contar la misma posicion).

    PRE: 
        b es un tablero bien formado.

    Args:
        b (board): El tablero del sudoku.
        n (number): El numero que se quiere poner
        pos (position): La posicion en donde se quiere poner el numero
        
    Returns:
        True si la linea no tiene repetidos.
    """   

    rowChecker : bool = True

    for place in range(len(board[pos[0]])):
        if board[pos[0]][place] == number:
            if (pos[0],place) != pos:
                rowChecker = False
    
    return rowChecker

# Funciona (cambiar nombres)
def column_checker (board, number, pos: Position) -> bool:

    """
    Dado un tablero, un numero y una posicion, te devuelve si no hay un numero igual a n en la 
    columna de la posicion dada en el tablero (sin contar la misma posicion).

    PRE: 
        b es un tablero bien formado.

    Args:
        b (board): El tablero del sudoku.
        n (number): El numero que se quiere poner
        pos (position): La posicion en donde se quiere poner el numero
        
    Returns:
        True si la columna no tiene repetidos.
    """   

    columnChecker : int = True

    for line in range(len(board)):
        for place in range(len(board[line])):
            if place == pos[1]:
                if (line,place) != pos:
                    if board[line][place] == number:
                        columnChecker = False

    return columnChecker

# Funciona (cambiar nombres)
def box_checker (board, number, pos: Position) -> bool:

    """
    Dado un tablero, un numero y una posicion, te devuelve si no hay un numero igual a n en la 
    caja de la posicion dada en el tablero (sin contar la misma posicion).

    PRE: 
        b es un tablero bien formado y la caja de pos no esta completa.

    Args:
        b (board): El tablero del sudoku.
        n (number): El numero que se quiere poner
        pos (position): La posicion en donde se quiere poner el numero
        
    Returns:
        True si la caja no tiene repetidos.
    """       

    boxChecker : bool = True

    box = box_printer (board, which_box(pos))
    box.remove(number)

    for num in box:    
        if number == num:
            boxChecker = False

    return boxChecker

# Funciona (cambiar nombres)
def singular_board (board, number, pos: Position) -> bool:

    """
    Dado un tablero, un numero y una posicion, te devuelve si no hay un numero repetido en la fila,
    caja y columna de la posicion dada.

    PRE: 
        b es un tablero bien formado.

    Args:
        b (board): El tablero del sudoku.
        n (number): El numero que se quiere poner
        pos (position): La posicion en donde se quiere poner el numero
        
    Returns:
        True si no hay un numero repetido ni en la caja, ni en la columna, ni en la fila de la 
        posicion.
    """           

    singularBoard : bool = True

    if not box_checker (board, number, pos):
        singularBoard = False

    if not column_checker (board, number, pos):
        singularBoard = False

    if not row_checker (board, number, pos):
        singularBoard = False

    return singularBoard

# Funciona (cambiar nombres)
def singular_game (board) -> bool:

    """
    Dado un tablero te devuelve si el sudoku esta bien formado, es decir si tiene algun numero
    repetido en la misma caja, fila o columna.

    PRE: 
        b es un tablero bien formado.

    Args:
        b (board): El tablero del sudoku.
        
    Returns:
        True si no hay numeros repetidos en la misma caja, fila o columna.
    """           

    singularGame : bool = True

    for line in range(len(board)):
        for place in range(len(board[line])):

            square = board[line][place]
            if square != 0:
                if not singular_board ((board), (square), ((line,place))):
                   singularGame = False

    return singularGame

print (singular_game (board))
