import os
from sys import exit

import pygame

import pieces


class Board:
    white = (220, 220, 220)
    black = (0, 68, 102)
    green = (50, 150, 50)
    red = (150, 0, 0)

    def __init__(self, size):
        #initialises necessary variables
        self.size = size
        self.screen = pygame.display.set_mode((size, size))

        self.icon = pygame.image.load(os.path.join(os.path.dirname(__file__), 'chess.png'))
        pygame.display.set_icon(self.icon)
        pygame.display.set_caption('Chess')
        self.clock = pygame.time.Clock()
        self.selectedsquare = None
        self.possiblesquares = []
        self.whiteEnPassantSquare = (None, None)  # stores the square for white's en passant
        self.blackEnPassantSquare = (None, None)  # stores the square for black's en passant
        self.isWhiteInCheck = False
        self.isBlackInCheck = False
        self.turns = 0

        #creates template to help initialise pieces
        #"""
        startPos = [
        ['Rb', 'Nb', 'Bb', 'Qb', 'Kb', 'Bb', 'Nb', 'Rb'],
        ['pb', 'pb', 'pb', 'pb', 'pb', 'pb', 'pb', 'pb'],
        ['', '', '', '', '', '', '', ''],
        ['', '', '', '', '', '', '', ''],
        ['', '', '', '', '', '', '', ''],
        ['', '', '', '', '', '', '', ''],
        ['pw', 'pw', 'pw', 'pw', 'pw', 'pw', 'pw', 'pw'],
        ['Rw', 'Nw', 'Bw', 'Qw', 'Kw', 'Bw', 'Nw', 'Rw'],
        ]
        
        """
        startPos = [
        ['', '', '', '', '', '', 'Bw', ''],
        ['', '', '', 'Kw', '', '', '', ''],
        ['', '', '', 'Nb', '', '', '', ''],
        ['Qw', '', '', 'Bb', '', '', '', ''],
        ['', 'Nw', '', '', '', '', '', ''],
        ['', '', '', '', '', 'Kb', '', ''],
        ['', '', 'Nw', '', '', '', 'Bb', ''],
        ['', '', '', '', '', '', '', '']
        ]
        """
        
        
        #adds pieces to board using self.startPos as a template
        self.whitePieces = {}
        self.blackPieces = {}

        self.whiteKingPos = (4, 7)
        self.blackKingPos = (4, 0)

        for i in range(8):
            for j in range(8):    
                #Pawns
                if startPos[i][j] == 'pw':
                    self.whitePieces.update({(j, i):pieces.Pawn('white', [j, i], self.size)})
                elif startPos[i][j] == 'pb':
                    self.blackPieces.update({(j, i):pieces.Pawn('black', [j, i], self.size)})

                #Knights
                elif startPos[i][j] == 'Nw':
                    self.whitePieces.update({(j, i):pieces.Knight('white', [j, i], self.size)})
                elif startPos[i][j] == 'Nb':
                    self.blackPieces.update({(j, i):pieces.Knight('black', [j, i], self.size)})

                #Bishops
                elif startPos[i][j] == 'Bw':
                    self.whitePieces.update({(j, i):pieces.Bishop('white', [j, i], self.size)})
                elif startPos[i][j] == 'Bb':
                    self.blackPieces.update({(j, i):pieces.Bishop('black', [j, i], self.size)})

                #Rooks
                elif startPos[i][j] == 'Rw':
                    self.whitePieces.update({(j, i):pieces.Rook('white', [j, i], self.size)})
                elif startPos[i][j] == 'Rb':
                    self.blackPieces.update({(j, i):pieces.Rook('black', [j, i], self.size)})

                #Queens
                elif startPos[i][j] == 'Qw':
                    self.whitePieces.update({(j, i):pieces.Queen('white', [j, i], self.size)})
                elif startPos[i][j] == 'Qb':
                    self.blackPieces.update({(j, i):pieces.Queen('black', [j, i], self.size)})

                #Kings
                elif startPos[i][j] == 'Kw':
                    self.whitePieces.update({(j, i):pieces.King('white', [j, i], self.size)})
                elif startPos[i][j] == 'Kb':
                    self.blackPieces.update({(j, i):pieces.King('black', [j, i], self.size)})
                    

    #checkerboard function pattern
    def draw_squares(self):
        self.screen.fill(self.black)
        for i in range(8):
            for j in range(8):
                if (i+j) % 2 == 0:
                    pygame.draw.rect(self.screen, self.white, pygame.Rect(j*(self.size)/8, i*self.size/8, self.size/8, self.size/8))

        #draws selected square
        if self.selectedsquare != None:
            pygame.draw.rect(self.screen, self.red, pygame.Rect((self.selectedsquare[0])*self.size/8, self.selectedsquare[1]*self.size/8, self.size/8, self.size/8))
            #draws squares selected piece can move to
            for square in self.possiblesquares:
                pygame.draw.rect(self.screen, self.green, pygame.Rect((square[0])*self.size/8, square[1]*self.size/8, self.size/8, self.size/8))
        
    #calls piece.draw function for each piece
    def draw_pieces(self):
        #draws white pieces
        for key in self.whitePieces:
            self.whitePieces[key].draw(self.screen, self.size)

        #draws black pieces
        for key in self.blackPieces:
            self.blackPieces[key].draw(self.screen, self.size)

    #finds identity of piece on a given square
    def get_piece_at_coord(self, square, isWhite, output='piece'):
        if output == 'piece':
            if isWhite == True:
                return self.whitePieces[square]
            else:
                return self.blackPieces[square]
        elif output == 'type':
            if isWhite == True:
                return self.whitePieces[square].name
            else:
                return self.blackPieces[square].name
                
    #tests if a piece exists on a given square
    def isPieceThere(self, square, White):
        if White == True:
            if square in self.whitePieces:
                return True
            else:
                return False
        else:
            if square in self.blackPieces:
                return True
            else:
                return False
            
    #promotes pawn to queen if it reaches the end of board
    def promotePawn(self, oldSquare, newSquare, isWhiteTurn):
        if isWhiteTurn:
            self.whitePieces.pop(oldSquare)
            self.whitePieces[newSquare] = pieces.Queen('white', newSquare, self.size)
        else:
            self.blackPieces.pop(oldSquare)
            self.blackPieces[newSquare] = pieces.Queen('black', newSquare, self.size)

    #tests if move will lead to a check
    def isCheck(self, isWhite, sameColourPieces, oppositeColourPieces, kingPos):
        #check vertical movement
        trialSquare = (kingPos[0] + 1, kingPos[1])
        while trialSquare[0] <= 7:
            if trialSquare in oppositeColourPieces:
                type = self.get_piece_at_coord(trialSquare, not isWhite, 'type')
                if type == 'Rook' or type == 'Queen' or (type == 'King' and abs(trialSquare[0] - kingPos[0]) == 1):
                    return True
                break
            elif trialSquare in sameColourPieces:
                break
            trialSquare = (trialSquare[0] + 1, trialSquare[1])
        
        trialSquare = (kingPos[0] - 1, kingPos[1])
        while trialSquare[0] >= 0:
            if trialSquare in oppositeColourPieces:
                type = self.get_piece_at_coord(trialSquare, not isWhite, 'type')
                if type == 'Rook' or type == 'Queen' or (type == 'King' and abs(trialSquare[0] - kingPos[0]) == 1):
                    return True
                break
            elif trialSquare in sameColourPieces:
                break
            trialSquare = (trialSquare[0] - 1, trialSquare[1])

        trialSquare = (kingPos[0], kingPos[1] + 1)
        while trialSquare[1] <= 7:
            if trialSquare in oppositeColourPieces:
                type = self.get_piece_at_coord(trialSquare, not isWhite, 'type')
                if type == 'Rook' or type == 'Queen' or (type == 'King' and abs(trialSquare[1] - kingPos[1]) == 1):
                    return True
                break
            elif trialSquare in sameColourPieces:
                break
            trialSquare = (trialSquare[0], trialSquare[1] + 1)

        trialSquare = (kingPos[0], kingPos[1] - 1)
        while trialSquare[1] >= 0:
            if trialSquare in oppositeColourPieces:
                type = self.get_piece_at_coord(trialSquare, not isWhite, 'type')
                if type == 'Rook' or type == 'Queen' or (type == 'King' and abs(trialSquare[1] - kingPos[1]) == 1):
                    return True
                break
            elif trialSquare in sameColourPieces:
                break
            trialSquare = (trialSquare[0], trialSquare[1] - 1)

        #check diagonal movement
        trialSquare = (kingPos[0] + 1, kingPos[1] + 1)
        while trialSquare[0] <= 7 and trialSquare[1] <= 7:
            if trialSquare in oppositeColourPieces:
                type = self.get_piece_at_coord(trialSquare, not isWhite, 'type')
                if type == 'Bishop' or type == 'Queen' or (abs(trialSquare[0] - kingPos[0]) == 1 and (type == 'King' or (type == 'Pawn' and isWhite == False))):
                    return True
                break
            elif trialSquare in sameColourPieces:
                break
            trialSquare = (trialSquare[0] + 1, trialSquare[1] + 1)

        trialSquare = (kingPos[0] - 1, kingPos[1] - 1)
        while trialSquare[0] >= 0 and trialSquare[1] >= 0:
            if trialSquare in oppositeColourPieces:
                type = self.get_piece_at_coord(trialSquare, not isWhite, 'type')
                if type == 'Bishop' or type == 'Queen' or (abs(trialSquare[0] - kingPos[0]) == 1 and (type == 'King' or (type == 'Pawn' and isWhite == True))):
                    return True
                break
            elif trialSquare in sameColourPieces:
                break
            trialSquare = (trialSquare[0] - 1, trialSquare[1] - 1)

        trialSquare = (kingPos[0] + 1, kingPos[1] - 1)
        while trialSquare[0] <= 7 and trialSquare[1] >= 0:
            if trialSquare in oppositeColourPieces:
                type = self.get_piece_at_coord(trialSquare, not isWhite, 'type')
                if type == 'Bishop' or type == 'Queen' or (abs(trialSquare[0] - kingPos[0]) == 1 and (type == 'King' or (type == 'Pawn' and isWhite == True))):
                    return True
                break
            elif trialSquare in sameColourPieces:
                break
            trialSquare = (trialSquare[0] + 1, trialSquare[1] - 1)

        trialSquare = (kingPos[0] - 1, kingPos[1] + 1)
        while trialSquare[0] >= 0 and trialSquare[1] <= 7:
            if trialSquare in oppositeColourPieces:
                type = self.get_piece_at_coord(trialSquare, not isWhite, 'type')
                if type == 'Bishop' or type == 'Queen' or (abs(trialSquare[0] - kingPos[0]) == 1 and (type == 'King' or (type == 'Pawn' and isWhite == False))):
                    return True
                break
            elif trialSquare in sameColourPieces:
                break
            trialSquare = (trialSquare[0] - 1, trialSquare[1] + 1)

        #check knight movement
        if (kingPos[0] + 2, kingPos[1] + 1) in oppositeColourPieces:
            if self.get_piece_at_coord((kingPos[0] + 2, kingPos[1] + 1), not isWhite, 'type') == 'Knight':
                return True
        if (kingPos[0] + 2, kingPos[1] - 1) in oppositeColourPieces:
            if self.get_piece_at_coord((kingPos[0] + 2, kingPos[1] - 1), not isWhite, 'type') == 'Knight':
                return True
        if (kingPos[0] - 2, kingPos[1] + 1) in oppositeColourPieces:
            if self.get_piece_at_coord((kingPos[0] - 2, kingPos[1] + 1), not isWhite, 'type') == 'Knight':
                return True
        if (kingPos[0] - 2, kingPos[1] - 1) in oppositeColourPieces:
            if self.get_piece_at_coord((kingPos[0] - 2, kingPos[1] - 1), not isWhite, 'type') == 'Knight':
                return True
        if (kingPos[0] + 1, kingPos[1] + 2) in oppositeColourPieces:
            if self.get_piece_at_coord((kingPos[0] + 1, kingPos[1] + 2), not isWhite, 'type') == 'Knight':
                return True
        if (kingPos[0] + 1, kingPos[1] - 2) in oppositeColourPieces:
            if self.get_piece_at_coord((kingPos[0] + 1, kingPos[1] - 2), not isWhite, 'type') == 'Knight':
                return True
        if (kingPos[0] - 1, kingPos[1] + 2) in oppositeColourPieces:
            if self.get_piece_at_coord((kingPos[0] - 1, kingPos[1] + 2), not isWhite, 'type') == 'Knight':
                return True
        if (kingPos[0] - 1, kingPos[1] - 2) in oppositeColourPieces:
            if self.get_piece_at_coord((kingPos[0] - 1, kingPos[1] - 2), not isWhite, 'type') == 'Knight':
                return True

        return False
    
    #eliminates moves that would put the king in check
    #this is done by simulating the move and checking if the king is in check after
    def eliminate_self_checking(self, isWhiteTurn, possiblesquares, selectedsquare, kingPos, isKingSelected=False):
        legal_moves = []
        if isWhiteTurn:
            for move in possiblesquares:
                #copy the white pieces to a temporary variable
                temp_white = self.whitePieces.copy()
                temp_black = self.blackPieces.copy()

                #simulate move
                temp_white[move] = temp_white.pop(selectedsquare)

                #remove captured piece if present
                if move in temp_black:
                    temp_black.pop(move)
                elif move == self.blackEnPassantSquare:
                    #if the piece is being moved en passant, it deletes the pawn that was captured
                    temp_black.pop((move[0], move[1] + 1))

                #check if the move puts the king in check
                if not self.isCheck(True, list(temp_white.keys()), list(temp_black.keys()), kingPos if not isKingSelected else move):
                    legal_moves.append(move)
        else:
            for move in possiblesquares:
                #copy the black pieces to a temporary variable
                temp_black = self.blackPieces.copy()
                temp_white = self.whitePieces.copy()

                #simulate move
                temp_black[move] = temp_black.pop(selectedsquare)

                #remove captured piece if present
                if move in temp_white:
                    temp_white.pop(move)
                elif move == self.whiteEnPassantSquare:
                    #if the piece is being moved en passant, it deletes the pawn that was captured
                    temp_white.pop((move[0], move[1] - 1))

                #check if the move puts the king in check
                if not self.isCheck(False, list(temp_black.keys()), list(temp_white.keys()), kingPos if not isKingSelected else move):
                    legal_moves.append(move)

        return legal_moves
    
    #checks if short castling is possible
    def can_short_castle(self, isWhiteTurn):
        if isWhiteTurn:
            try:
                if (5, 7) not in self.whitePieces and (6, 7) not in self.whitePieces and (5, 7) not in self.blackPieces and (6, 7) not in self.blackPieces:
                    if not self.whitePieces[(7, 7)].hasMoved:
                        if not self.isCheck(True, list(self.whitePieces.keys()), list(self.blackPieces.keys()), (5, 7)):
                            if not self.isCheck(True, list(self.whitePieces.keys()), list(self.blackPieces.keys()), (6, 7)):
                                return True
            except KeyError:
                return False
        else:
            try:
                if (5, 0) not in self.blackPieces and (6, 0) not in self.blackPieces and (5, 0) not in self.whitePieces and (6, 0) not in self.whitePieces:
                    if not self.blackPieces[(7, 0)].hasMoved:
                        if not self.isCheck(False, list(self.blackPieces.keys()), list(self.whitePieces.keys()), (5, 0)):
                            if not self.isCheck(False, list(self.blackPieces.keys()), list(self.whitePieces.keys()), (6, 0)):
                                return True
            except KeyError:
                return False

        return False

    #checks if long castling is possible
    def can_long_castle(self, isWhiteTurn):
        if isWhiteTurn:
            try:
                if (2, 7) not in self.whitePieces and (3, 7) not in self.whitePieces and (2, 7) not in self.blackPieces and (3, 7) not in self.blackPieces:
                    if not self.whitePieces[(0, 7)].hasMoved:
                        if not self.isCheck(True, list(self.whitePieces.keys()), list(self.blackPieces.keys()), (3, 7)):
                            if not self.isCheck(True, list(self.whitePieces.keys()), list(self.blackPieces.keys()), (2, 7)):
                                return True
            except KeyError:
                return False
        else:
            try:
                if (2, 0) not in self.blackPieces and (3, 0) not in self.blackPieces and (2, 0) not in self.whitePieces and (3, 0) not in self.whitePieces:
                    if not self.blackPieces[(0, 0)].hasMoved:
                        if not self.isCheck(False, list(self.blackPieces.keys()), list(self.whitePieces.keys()), (3, 0)):
                            if not self.isCheck(False, list(self.blackPieces.keys()), list(self.whitePieces.keys()), (2, 0)):
                                return True
            except KeyError:
                return False

        return False


def main():
    pygame.init()
    clock = pygame.time.Clock()
    running = True
    board = Board(1000)
    isWhiteTurn = True
    typeOfCastle = None

    #main loop
    while running:
        for event in pygame.event.get():
            #quitting code
            if event.type == pygame.QUIT:
                running = False
            
            #if the mouse is clicked
            elif event.type == pygame.MOUSEBUTTONUP:
                #converts position of mouse on screen to square on board
                pos = pygame.mouse.get_pos()
                clickedPos = (int(pos[0] / (board.size/8)), int(pos[1] / (board.size/8)))

                #if it is white's turn
                if isWhiteTurn:
                    #if the clicked position is a square that can be moved to
                    if clickedPos in board.possiblesquares:
                        #moves piece, if command is there to skip deletion of piece if that has already been done
                        isPromoted, board.whiteEnPassantSquare, typeOfCastle = board.whitePieces[board.selectedsquare].move(clickedPos, board.promotePawn)
                        if not isPromoted:
                            board.whitePieces[clickedPos] = board.whitePieces.pop(board.selectedsquare)

                        #destroys piece if the moving piece has landed on it
                        if board.isPieceThere(clickedPos, False):
                            board.blackPieces.pop(clickedPos)
                        elif clickedPos == board.blackEnPassantSquare:
                            #if the piece is being moved en passant, it deletes the piece that was captured
                            board.blackPieces.pop((clickedPos[0], clickedPos[1] + 1))

                        #if castling is done, it moves the rook
                        if typeOfCastle == 'short':
                            board.whitePieces[(5, 7)] = board.whitePieces.pop((7, 7))
                            board.whitePieces[(5, 7)].move((5, 7), board.promotePawn)
                        elif typeOfCastle == 'long':
                            board.whitePieces[(3, 7)] = board.whitePieces.pop((0, 7))
                            board.whitePieces[(3, 7)].move((3, 7), board.promotePawn)

                        #after moving, no piece is selected
                        board.selectedsquare = None
                        board.possiblesquares = []
                        selectedPiece = None
                        isWhiteTurn = False
                        board.blackEnPassantSquare = (None, None)
                        board.turns += 1

                        #updates the positions of the kings
                        #this is done so that the ischeck function can be used
                        for piece in board.whitePieces:
                            if board.whitePieces[piece].name == 'King':
                                board.whiteKingPos = board.whitePieces[piece].square
                                break

                        #checks if the king is in check
                        if board.isCheck(False, list(board.blackPieces.keys()), list(board.whitePieces.keys()), board.blackKingPos):
                            print("Black is in check!")
                            board.isBlackInCheck = True
                        else:
                            board.isBlackInCheck = False

                    elif board.selectedsquare != clickedPos:
                        #selects new square
                        board.selectedsquare = clickedPos
                        try:
                            #if a piece is on the square, it calculates the squares that the selected piece can move
                            board.possiblesquares, selectedPiece = board.get_piece_at_coord(clickedPos, True).find_possible_squares(board.whitePieces.keys(), board.blackPieces.keys(), board.blackEnPassantSquare)
                            
                            if selectedPiece == 'King' and not board.whitePieces[clickedPos].hasMoved and not board.isWhiteInCheck:
                                #if the selected piece is a king, it checks if castling is possible
                                if board.can_short_castle(True):
                                    #adds squares for castling
                                    board.possiblesquares.append((6, 7))

                                if board.can_long_castle(True):
                                    #adds squares for castling
                                    board.possiblesquares.append((2, 7))

                            board.possiblesquares = board.eliminate_self_checking(True, board.possiblesquares, board.selectedsquare, board.whiteKingPos, isKingSelected=(selectedPiece == 'King'))
                        except KeyError:
                            #if no piece is selected, there are no 'possible squares'
                            board.possiblesquares, selectedPiece = [], None
                        
                    else:
                        #deselects selected square
                        board.selectedsquare = None
                        selectedPiece = None
                        board.possiblesquares = []


                #if it is not white's turn, it must be black     
                else:
                    #if the clicked position is a square that can be moved to
                    if clickedPos in board.possiblesquares:
                        #moves piece, if command is there to skip deletion of piece if that has already been done
                        isPromoted, board.blackEnPassantSquare, typeOfCastle = board.blackPieces[board.selectedsquare].move(clickedPos, board.promotePawn)
                        if not isPromoted:
                            board.blackPieces[clickedPos] = board.blackPieces.pop(board.selectedsquare)

                        #destroys piece if the moving piece has landed on it
                        if board.isPieceThere(clickedPos, True):
                            board.whitePieces.pop(clickedPos)
                        elif clickedPos == board.whiteEnPassantSquare:
                            #if the piece is being moved en passant, it deletes the pawn that was captured
                            board.whitePieces.pop((clickedPos[0], clickedPos[1] - 1))

                        #if castling is done, it moves the rook
                        if typeOfCastle == 'short':
                            board.blackPieces[(5, 0)] = board.blackPieces.pop((7, 0))
                            board.blackPieces[(5, 0)].move((5, 0), board.promotePawn)
                        elif typeOfCastle == 'long':
                            board.blackPieces[(3, 0)] = board.blackPieces.pop((0, 0))
                            board.blackPieces[(3, 0)].move((3, 0), board.promotePawn)

                        #after moving, no piece is selected
                        board.selectedsquare = None
                        board.possiblesquares = []
                        selectedPiece = None
                        isWhiteTurn = True
                        board.whiteEnPassantSquare = (None, None)
                        board.turns += 1

                        #updates the positions of the kings
                        #this is done so that the ischeck function can be used           
                        for piece in board.blackPieces:
                            if board.blackPieces[piece].name == 'King':
                                board.blackKingPos = board.blackPieces[piece].square
                                break

                        #checks if the king is in check
                        if board.isCheck(True, list(board.whitePieces.keys()), list(board.blackPieces.keys()), board.whiteKingPos):
                            print("White is in check!")
                            board.isWhiteInCheck = True
                        else:
                            board.isWhiteInCheck = False

                    elif board.selectedsquare != clickedPos:
                        #selects new square
                        board.selectedsquare = clickedPos
                        try:
                            #if a piece is on the square, it calculates the squares that the selected piece can move
                            board.possiblesquares, selectedPiece = board.get_piece_at_coord(clickedPos, False).find_possible_squares(board.blackPieces.keys(), board.whitePieces.keys(), board.whiteEnPassantSquare)
                            
                            if selectedPiece == 'King' and not board.blackPieces[clickedPos].hasMoved and not board.isBlackInCheck:
                                #if the selected piece is a king, it checks if castling is possible
                                if board.can_short_castle(False):
                                    #adds squares for castling
                                    board.possiblesquares.append((6, 0))
                                    
                                if board.can_long_castle(False):
                                    #adds squares for castling
                                    board.possiblesquares.append((2, 0))

                            board.possiblesquares = board.eliminate_self_checking(False, board.possiblesquares, board.selectedsquare, board.blackKingPos, isKingSelected=(selectedPiece == 'King'))

                        except KeyError:
                            #if no piece is selected, there are no 'possible squares'
                            board.possiblesquares, selectedPiece = [], None
                    
                    else:
                        #deselects selected square
                        board.selectedsquare = None
                        selectedPiece = None
                        board.possiblesquares = []



        #calls drawing functions in board class
        board.draw_squares()
        board.draw_pieces()
        pygame.display.flip()    
        clock.tick(20)   

    pygame.quit()
    exit()
 
if __name__ == "__main__":
    main()