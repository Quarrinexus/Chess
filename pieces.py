import os

import pygame


class Pawn:
    def __init__(self, colour, coords, screensize):
        if colour == 'white':
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), 'White/pawn.png'))
            self.colour = 'White'
        else:
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), 'Black/pawn.png'))
            self.colour = 'Black'
        self.name = "Pawn"
        self.image = pygame.transform.scale(self.image, (screensize/8, screensize/8))
        self.hasMoved = False
        self.square = tuple(coords)
        self.phantom = (None, None) #used for en passant

    def draw(self, screen, screensize):
        screen.blit(self.image, (self.square[0]*screensize/8 - screensize/256, self.square[1]*screensize/8))

    def move(self, newPos, promote):
        promoted = False
        oldSquare = self.square
        self.square = tuple(newPos)
        if abs(self.square[1] - oldSquare[1]) == 2:
            self.phantom = ((self.square[0], self.square[1] + (1 if self.colour == 'White' else -1)))
        else:
            self.phantom = (None, None)
        self.hasMoved = True
        if self.square[1] == 0 or self.square[1] == 7:
            promoted = True
            if self.colour == 'White':
                promote(oldSquare, self.square, True)
            else:
                promote(oldSquare, self.square, False)
        return promoted, self.phantom, None

    def find_possible_squares(self, sameColourCoords, otherColourCoords, enPassantSquare):
        possiblesquares = []

        if self.colour == 'White':
            if not self.hasMoved:
                if (self.square[0], self.square[1] - 1) not in sameColourCoords and (self.square[0], self.square[1] - 1) not in otherColourCoords:
                    possiblesquares.append((self.square[0], self.square[1] - 1))
                    if (self.square[0], self.square[1] - 2) not in sameColourCoords and (self.square[0], self.square[1] - 2) not in otherColourCoords:
                        possiblesquares.append((self.square[0], self.square[1] - 2))
            
            if (self.square[0], self.square[1] - 1) not in sameColourCoords and (self.square[0], self.square[1] - 1) not in otherColourCoords: 
                possiblesquares.append((self.square[0], self.square[1] - 1))

            if (self.square[0] - 1, self.square[1] - 1) in otherColourCoords or (self.square[0] - 1, self.square[1] - 1) == enPassantSquare:
                possiblesquares.append((self.square[0] - 1, self.square[1] - 1))
            if (self.square[0] + 1, self.square[1] - 1) in otherColourCoords or (self.square[0] + 1, self.square[1] - 1) == enPassantSquare:
                possiblesquares.append((self.square[0] + 1, self.square[1] - 1))
        

        else:
            if not self.hasMoved:
                if (self.square[0], self.square[1] + 1) not in sameColourCoords and (self.square[0], self.square[1] + 1) not in otherColourCoords:
                    possiblesquares.append((self.square[0], self.square[1] + 1))
                    if (self.square[0], self.square[1] + 2) not in sameColourCoords and (self.square[0], self.square[1] + 2) not in otherColourCoords:
                        possiblesquares.append((self.square[0], self.square[1] + 2))

            if (self.square[0], self.square[1] + 1) not in sameColourCoords and (self.square[0], self.square[1] + 1) not in otherColourCoords: 
                possiblesquares.append((self.square[0], self.square[1] + 1))

            if (self.square[0] - 1, self.square[1] + 1) in otherColourCoords or (self.square[0] - 1, self.square[1] + 1) == enPassantSquare:
                possiblesquares.append((self.square[0] - 1, self.square[1] + 1))
            if (self.square[0] + 1, self.square[1] + 1) in otherColourCoords or (self.square[0] + 1, self.square[1] + 1) == enPassantSquare:
                possiblesquares.append((self.square[0] + 1, self.square[1] + 1))
                
        return possiblesquares, self.name



class Knight:
    def __init__(self, colour, coords, screensize):
        if colour == 'white':
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), 'White/knight.png'))
            self.colour = 'White'
        else:
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), 'Black/knight.png'))
            self.colour = 'Black'
        self.name = "Knight"
        self.image = pygame.transform.scale(self.image, (screensize/8, screensize/8))
        self.square = tuple(coords)

    def draw(self, screen, screensize):
        screen.blit(self.image, (self.square[0]*screensize/8 - screensize/256, self.square[1]*screensize/8))

    def move(self, newPos, promote):
        self.square = tuple(newPos)
        return False, (None, None), None

    def find_possible_squares(self, sameColourCoords, otherColourCoords, enPassantSquare):
        possiblesquares = []

        if self.square[0] + 2 <= 7:
            if self.square[1] + 1 <= 7 and (self.square[0] + 2, self.square[1] + 1) not in sameColourCoords:
                possiblesquares.append((self.square[0] + 2, self.square[1] + 1))
            if self.square[1] - 1 >= 0 and (self.square[0] + 2, self.square[1] - 1) not in sameColourCoords:
                possiblesquares.append((self.square[0] + 2, self.square[1] - 1))
        if self.square[0] - 2 >= 0:
            if self.square[1] + 1 <= 7 and (self.square[0] - 2, self.square[1] + 1) not in sameColourCoords:
                possiblesquares.append((self.square[0] - 2, self.square[1] + 1))
            if self.square[1] - 1 >= 0 and (self.square[0] - 2, self.square[1] - 1) not in sameColourCoords:
                possiblesquares.append((self.square[0] - 2, self.square[1] - 1))
        if self.square[1] + 2 <= 7:
            if self.square[0] + 1 <= 7 and (self.square[0] + 1, self.square[1] + 2) not in sameColourCoords:
                possiblesquares.append((self.square[0] + 1, self.square[1] + 2))
            if self.square[0] - 1 >= 0 and (self.square[0] - 1, self.square[1] + 2) not in sameColourCoords:
                possiblesquares.append((self.square[0] - 1, self.square[1] + 2))
        if self.square[1] - 2 >= 0:
            if self.square[0] + 1 <= 7 and (self.square[0] + 1, self.square[1] - 2) not in sameColourCoords:
                possiblesquares.append((self.square[0] + 1, self.square[1] - 2))
            if self.square[0] - 1 >= 0 and (self.square[0] - 1, self.square[1] - 2) not in sameColourCoords:
                possiblesquares.append((self.square[0] - 1, self.square[1] - 2))
        
        return possiblesquares, self.name



class Bishop:
    def __init__(self, colour, coords, screensize):
        if colour == 'white':
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), 'White/bishop.png'))
            self.colour = 'White'
        else:
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), 'Black/bishop.png'))
            self.colour = 'Black'
        self.name = "Bishop"
        self.image = pygame.transform.scale(self.image, (screensize/8, screensize/8))
        self.square = tuple(coords)

    def draw(self, screen, screensize):
        screen.blit(self.image, (self.square[0]*screensize/8 - screensize/256, self.square[1]*screensize/8))

    def move(self, newPos, promote):
        self.square = tuple(newPos)
        return False, (None, None), None

    def find_possible_squares(self, sameColourCoords, otherColourCoords, enPassantSquare):
        possiblesquares = []
        
        trialSquare = (self.square[0] + 1, self.square[1] + 1)
        while trialSquare[0] <= 7 and trialSquare[1] <= 7 and trialSquare not in sameColourCoords and (trialSquare[0] - 1, trialSquare[1] - 1) not in otherColourCoords:
            possiblesquares.append(trialSquare)
            trialSquare = (trialSquare[0] + 1, trialSquare[1] + 1)

        trialSquare = (self.square[0] - 1, self.square[1] - 1)
        while trialSquare[0] >= 0 and trialSquare[1] >= 0 and trialSquare not in sameColourCoords and (trialSquare[0] + 1, trialSquare[1] + 1) not in otherColourCoords:
            possiblesquares.append(trialSquare)
            trialSquare = (trialSquare[0] - 1, trialSquare[1] - 1)

        trialSquare = (self.square[0] + 1, self.square[1] - 1)
        while trialSquare[0] <= 7 and trialSquare[1] >= 0 and trialSquare not in sameColourCoords and (trialSquare[0] - 1, trialSquare[1] + 1) not in otherColourCoords:
            possiblesquares.append(trialSquare)
            trialSquare = (trialSquare[0] + 1, trialSquare[1] - 1)

        trialSquare = (self.square[0] - 1, self.square[1] + 1)
        while trialSquare[0] >= 0 and trialSquare[1] <= 7 and trialSquare not in sameColourCoords and (trialSquare[0] + 1, trialSquare[1] - 1) not in otherColourCoords:
            possiblesquares.append(trialSquare)
            trialSquare = (trialSquare[0] - 1, trialSquare[1] + 1)

        return possiblesquares, self.name



class Rook:
    def __init__(self, colour, coords, screensize):
        if colour == 'white':
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), 'White/rook.png'))
            self.colour = 'White'
        else:
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), 'Black/rook.png'))
            self.colour = 'Black'
        self.name = "Rook"
        self.image = pygame.transform.scale(self.image, (screensize/8, screensize/8))
        self.hasMoved = False
        self.square = tuple(coords)

    def draw(self, screen, screensize):
        screen.blit(self.image, (self.square[0]*screensize/8 - screensize/256, self.square[1]*screensize/8))

    def move(self, newPos, promote):
        self.square = tuple(newPos)
        self.hasMoved = True
        return False, (None, None), None

    def find_possible_squares(self, sameColourCoords, otherColourCoords, enPassantSquare):
        possiblesquares = []
        
        trialSquare = (self.square[0] + 1, self.square[1])
        while trialSquare[0] <= 7 and trialSquare not in sameColourCoords and (trialSquare[0] - 1, trialSquare[1]) not in otherColourCoords:
            possiblesquares.append(trialSquare)
            trialSquare = (trialSquare[0] + 1, trialSquare[1])
        
        trialSquare = (self.square[0] - 1, self.square[1])
        while trialSquare[0] >= 0 and trialSquare not in sameColourCoords and (trialSquare[0] + 1, trialSquare[1]) not in otherColourCoords:
            possiblesquares.append(trialSquare)
            trialSquare = (trialSquare[0] - 1, trialSquare[1])

        trialSquare = (self.square[0], self.square[1] + 1)
        while trialSquare[1] <= 7 and trialSquare not in sameColourCoords and (trialSquare[0], trialSquare[1] - 1) not in otherColourCoords:
            possiblesquares.append(trialSquare)
            trialSquare = (trialSquare[0], trialSquare[1] + 1)

        trialSquare = (self.square[0], self.square[1] - 1)
        while trialSquare[1] >= 0 and trialSquare not in sameColourCoords and (trialSquare[0], trialSquare[1] + 1) not in otherColourCoords:
            possiblesquares.append(trialSquare)
            trialSquare = (trialSquare[0], trialSquare[1] - 1)
        
        return possiblesquares, self.name



class Queen:
    def __init__(self, colour, coords, screensize):
        if colour == 'white':
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), 'White/queen.png'))
            self.colour = 'White'
        else:
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), 'Black/queen.png'))
            self.colour = 'Black'
        self.name = "Queen"
        self.image = pygame.transform.scale(self.image, (screensize/8, screensize/8))
        self.square = tuple(coords)

    def draw(self, screen, screensize):
        screen.blit(self.image, (self.square[0]*screensize/8, self.square[1]*screensize/8))

    def move(self, newPos, promote):
        self.square = tuple(newPos)
        return False, (None, None), None

    def find_possible_squares(self, sameColourCoords, otherColourCoords, enPassantSquare):
        possiblesquares = []
        
        #vertical and horizontal movement
        trialSquare = (self.square[0] + 1, self.square[1])
        while trialSquare[0] <= 7 and trialSquare not in sameColourCoords and (trialSquare[0] - 1, trialSquare[1]) not in otherColourCoords:
            possiblesquares.append(trialSquare)
            trialSquare = (trialSquare[0] + 1, trialSquare[1])
        
        trialSquare = (self.square[0] - 1, self.square[1])
        while trialSquare[0] >= 0 and trialSquare not in sameColourCoords and (trialSquare[0] + 1, trialSquare[1]) not in otherColourCoords:
            possiblesquares.append(trialSquare)
            trialSquare = (trialSquare[0] - 1, trialSquare[1])

        trialSquare = (self.square[0], self.square[1] + 1)
        while trialSquare[1] <= 7 and trialSquare not in sameColourCoords and (trialSquare[0], trialSquare[1] - 1) not in otherColourCoords:
            possiblesquares.append(trialSquare)
            trialSquare = (trialSquare[0], trialSquare[1] + 1)

        trialSquare = (self.square[0], self.square[1] - 1)
        while trialSquare[1] >= 0 and trialSquare not in sameColourCoords and (trialSquare[0], trialSquare[1] + 1) not in otherColourCoords:
            possiblesquares.append(trialSquare)
            trialSquare = (trialSquare[0], trialSquare[1] - 1)    

        #diagonal movement
        trialSquare = (self.square[0] + 1, self.square[1] + 1)
        while trialSquare[0] <= 7 and trialSquare[1] <= 7 and trialSquare not in sameColourCoords and (trialSquare[0] - 1, trialSquare[1] - 1) not in otherColourCoords:
            possiblesquares.append(trialSquare)
            trialSquare = (trialSquare[0] + 1, trialSquare[1] + 1)

        trialSquare = (self.square[0] - 1, self.square[1] - 1)
        while trialSquare[0] >= 0 and trialSquare[1] >= 0 and trialSquare not in sameColourCoords and (trialSquare[0] + 1, trialSquare[1] + 1) not in otherColourCoords:
            possiblesquares.append(trialSquare)
            trialSquare = (trialSquare[0] - 1, trialSquare[1] - 1)

        trialSquare = (self.square[0] + 1, self.square[1] - 1)
        while trialSquare[0] <= 7 and trialSquare[1] >= 0 and trialSquare not in sameColourCoords and (trialSquare[0] - 1, trialSquare[1] + 1) not in otherColourCoords:
            possiblesquares.append(trialSquare)
            trialSquare = (trialSquare[0] + 1, trialSquare[1] - 1)

        trialSquare = (self.square[0] - 1, self.square[1] + 1)
        while trialSquare[0] >= 0 and trialSquare[1] <= 7 and trialSquare not in sameColourCoords and (trialSquare[0] + 1, trialSquare[1] - 1) not in otherColourCoords:
            possiblesquares.append(trialSquare)
            trialSquare = (trialSquare[0] - 1, trialSquare[1] + 1)
 

        return possiblesquares, self.name
    


class King:
    def __init__(self, colour, coords, screensize):
        if colour == 'white':
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), 'White/king.png'))
            self.colour = 'White'
        else:
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), 'Black/king.png'))
            self.colour = 'Black'
        self.name = "King"
        self.image = pygame.transform.scale(self.image, (screensize/8, screensize/8))
        self.hasMoved = False
        self.square = tuple(coords)

    def draw(self, screen, screensize):
        screen.blit(self.image, (self.square[0]*screensize/8 - screensize/256, self.square[1]*screensize/8))

    def move(self, newPos, promote):
        oldSquare = self.square
        self.square = tuple(newPos)
        self.hasMoved = True
        return False, (None, None), 'short' if oldSquare[0] - self.square[0] == -2 else 'long' if oldSquare[0] - self.square[0] == 2 else None

    def find_possible_squares(self, sameColourCoords, otherColourCoords, enPassantSquare):
        possiblesquares = []
        
        #horizontal and vertical movement
        trialSquare = (self.square[0] + 1, self.square[1])
        if trialSquare[0] <= 7 and trialSquare not in sameColourCoords:
            possiblesquares.append(trialSquare)
        
        trialSquare = (self.square[0] - 1, self.square[1])
        if trialSquare[0] >= 0 and trialSquare not in sameColourCoords:
            possiblesquares.append(trialSquare)

        trialSquare = (self.square[0], self.square[1] + 1)
        if trialSquare[1] <= 7 and trialSquare not in sameColourCoords:
            possiblesquares.append(trialSquare)

        trialSquare = (self.square[0], self.square[1] - 1)
        if trialSquare[1] >= 0 and trialSquare not in sameColourCoords:
            possiblesquares.append(trialSquare)
        
        #diagonal movement
        trialSquare = (self.square[0] + 1, self.square[1] + 1)
        if trialSquare[0] <= 7 and trialSquare[1] <= 7 and trialSquare not in sameColourCoords:
            possiblesquares.append(trialSquare)

        trialSquare = (self.square[0] - 1, self.square[1] - 1)
        if trialSquare[0] >= 0 and trialSquare[1] >= 0 and trialSquare not in sameColourCoords:
            possiblesquares.append(trialSquare)

        trialSquare = (self.square[0] + 1, self.square[1] - 1)
        if trialSquare[0] <= 7 and trialSquare[1] >= 0 and trialSquare not in sameColourCoords:
            possiblesquares.append(trialSquare)

        trialSquare = (self.square[0] - 1, self.square[1] + 1)
        if trialSquare[0] >= 0 and trialSquare[1] <= 7 and trialSquare not in sameColourCoords:
            possiblesquares.append(trialSquare)

        return possiblesquares, self.name

#for testing
if __name__ == "__main__":
    pass