from typing import NamedTuple

ALTO = 9
ANCHO = 9


#### Square
"""
class EmptySquare(Enum)

Square = EmptySquare | 'EMPTY'

#### Board

Board = list[list[Square]]

"""
#### Box




#### Position

class Position(NamedTuple):
    row : int
    column : int

