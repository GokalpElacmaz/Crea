import pygame as p

class GameState():
    def __init__(self):
        self.board = [
            ["--", "--", "--", "--", "bd", "bO", "bI", "bN"],
            ["--", "--", "--", "--", "--", "bd", "bS", "bI"],
            ["--", "--", "--", "--", "--", "--", "bd", "bB"],
            ["--", "--", "--", "--", "--", "--", "--", "bd"],
            ["wd", "--", "--", "--", "--", "--", "--", "--"],
            ["wB", "wd", "--", "--", "--", "--", "--", "--"],
            ["wI", "wS", "wd", "--", "--", "--", "--", "--"],
            ["wN", "wI", "wO", "wd", "--", "--", "--", "--"]]
        self.movefunctions = {"d": self.getDepressionMoves, "N": self.getNarcissismMoves, "B": self.getBipolarMoves,
                              "O": self.getObsessionMoves, "I": self.getIdentityMoves, "S": self.getSchizophreniaMoves}
        self.whiteToMove = True
        self.moveLog = []
        self.Psychamenos = False
        self.Psycheros = False
        self.wO = 1
        self.wB = 1
        self.wS = 1
        self.wN = 1
        self.bO = 1
        self.bB = 1
        self.bS = 1
        self.bN = 1
    def MakeMove(self, move):
        first_state = self.board[move.startRow][move.startCol]
        last_state = self.board[move.endRow][move.endCol]
        print(first_state)
        print(last_state)
        self.board[move.startRow][move.startCol] = "--"
        self.board[move.endRow][move.endCol] = move.pieceMoved
        if first_state[1] == "B" and last_state != "--":
            self.board[move.endRow][move.endCol] = first_state[0] + last_state[1]
        if (move.startRow, move.startCol) == (move.endRow, move.endCol):
            if "S" in first_state:
                self.board[move.endRow][move.endCol] = first_state[0:1] + "B"
            if "O" in first_state:
                if first_state[0] == "w":
                    self.wO += 1
                else:
                    self.bO +=1
                self.board[move.endRow][move.endCol] = "--"
            if "d" in first_state:
                if "x" in self.board[move.endRow][move.endCol]:
                    self.board[move.endRow][move.endCol] = self.board[move.endRow][move.endCol][0:2]
                else:
                    self.board[move.endRow][move.endCol] += "x"
            if "I" in first_state:
                if "x" in self.board[move.endRow][move.endCol]:
                    self.board[move.endRow][move.endCol] = self.board[move.endRow][move.endCol][0:2]
                else:
                    self.board[move.endRow][move.endCol] += "x"
        self.moveLog.append(move)
        #print(self.moveLog)
        self.whiteToMove = not self.whiteToMove
    def UndoMove(self):
        if len(self.moveLog) != 0:

            move = self.moveLog.pop()
            print(self.board[move.startRow][move.startCol], self.board[move.endRow][move.endCol])
            if self.board[move.startRow][move.startCol] == self.board[move.endRow][move.endCol]:
                var = self.board[move.startRow][move.startCol]
                if var == "bO":
                    self.bO += 1
                elif var == "bS":
                    self.bS += 1
                elif var == "bN":
                    self.bN += 1
                elif var == "bB":
                    self.bB += 1
                elif var == "wO":
                    self.wO += 1
                elif var == "wS":
                    self.wS += 1
                elif var == "wN":
                    self.wN += 1
                elif var == "wB":
                    self.wB += 1
                elif var == "--":
                    if self.whiteToMove:
                        self.bO -= 1
                    else:
                        self.wO -= 1
            self.board[move.startRow][move.startCol] = move.pieceMoved
            self.board[move.endRow][move.endCol] = move.pieceCaptured
            self.whiteToMove = not self.whiteToMove
    def getValidMoves(self):
        return self.getAllPossibleMoves()
    def getAllPossibleMoves(self):
        moves = []
        beraber = True
        for r in range(len(self.board)):
            for c in range(len(self.board[r])):
                if self.board[r][c] != "--":
                    beraber = False
                turn = self.board[r][c][0]
                if (turn == "w" and self.whiteToMove) or (turn == "b" and not self.whiteToMove):
                    piece = self.board[r][c][1]
                    self.movefunctions[piece](r,c,moves)
        if beraber == True:
            self.Psycheros = True
            print("Psycheros")
        else:
            self.Psycheros = False

        a = self.board[4][4][0]
        b = self.board[4][3][0]
        c = self.board[3][4][0]
        d = self.board[3][3][0]
        if a == b == c == d == "w" or a == b == c == d == "b":
            self.Psychamenos = True
            print("Psychamenos")
        else:
            self.Psychamenos = False
        if self.Psycheros == False and self.Psychamenos == False:
            return moves
    def putPieces(self, move, piece):
        if piece == "o":
            if self.whiteToMove and self.wO != 0:
                if self.board[move.startRow][move.startCol] == "--" and (move.startRow == 7 or move.startCol == 0):
                    self.board[move.startRow][move.startCol] = "wO"
                    self.wO -= 1
                    self.moveLog.append(move)
                    self.whiteToMove = not self.whiteToMove
            if not self.whiteToMove and self.bO != 0:
                if self.board[move.startRow][move.startCol] == "--" and (move.startRow == 0 or move.startCol == 7):
                    self.board[move.startRow][move.startCol] = "bO"
                    self.bO -= 1
                    self.moveLog.append(move)
                    self.whiteToMove = not self.whiteToMove
        elif piece == "n":
            if self.whiteToMove and self.wN != 0:
                if self.board[move.startRow][move.startCol] == "--" and (move.startRow == 7 or move.startCol == 0):
                    self.board[move.startRow][move.startCol] = "wN"
                    self.wN -= 1
                    self.moveLog.append(move)
                    self.whiteToMove = not self.whiteToMove
            if not self.whiteToMove and self.bN != 0:
                if self.board[move.startRow][move.startCol] == "--" and (move.startRow == 0 or move.startCol == 7):
                    self.board[move.startRow][move.startCol] = "bN"
                    self.bN -= 1
                    self.moveLog.append(move)
                    self.whiteToMove = not self.whiteToMove
        elif piece == "s":
            if self.whiteToMove and self.wS != 0:
                if self.board[move.startRow][move.startCol] == "--" and (move.startRow == 7 or move.startCol == 0):
                    self.board[move.startRow][move.startCol] = "wS"
                    self.wS -= 1
                    self.moveLog.append(move)
                    self.whiteToMove = not self.whiteToMove
            if not self.whiteToMove and self.bS != 0:
                if self.board[move.startRow][move.startCol] == "--" and (move.startRow == 0 or move.startCol == 7):
                    self.board[move.startRow][move.startCol] = "bS"
                    self.bS -= 1
                    self.moveLog.append(move)
                    self.whiteToMove = not self.whiteToMove
        elif piece == "b":
            if self.whiteToMove and self.wB != 0:
                if self.board[move.startRow][move.startCol] == "--" and (move.startRow == 7 or move.startCol == 0):
                    self.board[move.startRow][move.startCol] = "wB"
                    self.wB -= 1
                    self.moveLog.append(move)
                    self.whiteToMove = not self.whiteToMove
            if not self.whiteToMove and self.bB != 0:
                if self.board[move.startRow][move.startCol] == "--" and (move.startRow == 0 or move.startCol == 7):
                    self.board[move.startRow][move.startCol] = "bB"
                    self.bB -= 1
                    self.moveLog.append(move)
                    self.whiteToMove = not self.whiteToMove
    def NarcissistorNot(self,r,c):
        if self.board[r][c][0]=="w":
            try:
                if self.board[r+1][c] == "bN":
                    return True
            except:
                pass
            try:
                if r-1>-1:
                    if self.board[r-1][c] == "bN":
                        return True
            except:
                pass
            try:
                if self.board[r+1][c+1] == "bN":
                    return True
            except:
                pass
            try:
                if c - 1 > -1:
                    if self.board[r+1][c-1] == "bN":
                        return True
            except:
                pass
            try:
                if r - 1 > -1:
                    if self.board[r-1][c+1] == "bN":
                        return True
            except:
                pass
            try:
                if r - 1 > -1 and c -1 > -1:
                    if self.board[r-1][c-1] == "bN":
                        return True
            except:
                pass
            try:
                if self.board[r][c+1] == "bN":
                    return True
            except:
                pass
            try:
                if r - 1 > -1:
                    if self.board[r][c-1] == "bN" :
                        return True
            except:
                pass

        else:
            try:
                if self.board[r+1][c] == "wN":
                    return True
            except:
                pass
            try:
                if r - 1 > -1:
                    if self.board[r-1][c] == "wN":
                        return True
            except:
                pass
            try:
                if self.board[r+1][c+1] == "wN":
                    return True
            except:
                pass
            try:
                if c - 1 > -1:
                    if self.board[r+1][c-1] == "wN":
                        return True
            except:
                pass
            try:
                if r - 1 > -1:
                    if self.board[r-1][c+1] == "wN":
                        return True
            except:
                pass
            try:
                if r - 1 > -1 and c-1>-1:
                    if self.board[r-1][c-1] == "wN":
                        return True
            except:
                pass
            try:
                if self.board[r][c+1] == "wN":
                    return True
            except:
                pass
            try:
                if c - 1 > -1:
                    if self.board[r][c-1] == "wN" :
                        return True
            except:
                pass
        return False


    def getDepressionMoves(self,r,c,moves):
        if self.whiteToMove:
            if self.NarcissistorNot(r,c)==False:
                if self.board[r][c]=="wd":
                    if r != 0:
                        if self.board[r-1][c] == "--" or self.board[r-1][c][0] == "b":
                            moves.append(Move((r,c),(r-1,c),self.board))
                else:
                    if c != 7:
                        if self.board[r][c+1] == "--" or self.board[r][c+1][0] == "b":
                            moves.append(Move((r,c),(r,c+1),self.board))
        else:
            if self.NarcissistorNot(r, c) == False:
                if self.board[r][c]=="bd":
                    if r != 7:
                        if self.board[r+1][c]=="--" or self.board[r+1][c][0]=="w":
                            moves.append(Move((r,c),(r+1,c),self.board))
                else:
                    if c != 0:
                        if self.board[r][c-1]=="--" or self.board[r][c-1][0]=="w":
                            moves.append(Move((r,c),(r,c-1),self.board))
        moves.append(Move((r,c), (r,c), self.board))

    def getObsessionMoves(self,r,c,moves):
        if self.whiteToMove:
            if self.NarcissistorNot(r, c) == False:
                try:
                    if self.board[r-2][c+1] == "--" or self.board[r-2][c+1][0] == "b":
                        moves.append(Move((r,c),(r-2,c+1), self.board))
                except:
                    pass
                try:
                    if self.board[r-1][c+2] == "--" or self.board[r-1][c+2][0] == "b":
                        moves.append(Move((r,c),(r-1,c+2), self.board))
                except:
                    pass
                try:
                    if self.board[r+1][c+2] == "--" or self.board[r+1][c+2][0] == "b":
                        moves.append(Move((r,c),(r+1,c+2), self.board))
                except:
                    pass
                try:
                    if self.board[r+2][c+1] == "--" or self.board[r+2][c+1][0] == "b":
                        moves.append(Move((r,c),(r+2,c+1), self.board))
                except:
                    pass
                try:
                    if self.board[r+2][c-1] == "--" or self.board[r+2][c-1][0] == "b":
                        moves.append(Move((r,c),(r+2,c-1), self.board))
                except:
                    pass
                try:
                    if self.board[r-2][c-1] == "--" or self.board[r-2][c-1][0] == "b":
                        moves.append(Move((r,c),(r-2,c-1), self.board))
                except:
                    pass
                try:
                    if self.board[r-1][c-2] == "--" or self.board[r-1][c-2][0] == "b":
                        moves.append(Move((r,c),(r-1,c-2), self.board))
                except:
                    pass
                try:
                    if self.board[r+1][c-2] == "--" or self.board[r+1][c-2][0] == "b":
                        moves.append(Move((r,c),(r+1,c-2), self.board))
                except:
                    pass
                try:
                    if self.board[r-1][c+1] == "--" or self.board[r-1][c+1][0] == "b":
                        moves.append(Move((r,c),(r-1,c+1), self.board))
                        try:
                            if self.board[r - 2][c + 2] == "--" or self.board[r - 2][c + 2][0] == "b":
                                moves.append(Move((r, c), (r - 2, c + 2), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r+1][c+1] == "--" or self.board[r+1][c+1][0] == "b":
                        moves.append(Move((r,c),(r+1,c+1), self.board))
                        try:
                            if self.board[r + 2][c + 2] == "--" or self.board[r + 2][c + 2][0] == "b":
                                moves.append(Move((r, c), (r + 2, c + 2), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r-1][c-1] == "--" or self.board[r-1][c-1][0] == "b":
                        moves.append(Move((r,c),(r-1,c-1), self.board))

                        try:
                            if self.board[r - 2][c - 2] == "--" or self.board[r - 2][c - 2][0] == "b":
                                moves.append(Move((r, c), (r - 2, c - 2), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r+1][c-1] == "--" or self.board[r+1][c-1][0] == "b":
                        moves.append(Move((r,c),(r+1,c-1), self.board))

                        try:
                            if self.board[r + 2][c - 2] == "--" or self.board[r + 2][c - 2][0] == "b":
                                moves.append(Move((r, c), (r + 2, c - 2), self.board))
                        except:
                            pass
                except:
                    pass
        else:
            if self.NarcissistorNot(r, c) == False:
                try:
                    if self.board[r - 2][c + 1] == "--" or self.board[r - 2][c + 1][0] == "w":
                        moves.append(Move((r, c), (r - 2, c + 1), self.board))
                except:
                    pass
                try:
                    if self.board[r - 1][c + 2] == "--" or self.board[r - 1][c + 2][0] == "w":
                        moves.append(Move((r, c), (r - 1, c + 2), self.board))
                except:
                    pass
                try:
                    if self.board[r + 1][c + 2] == "--" or self.board[r + 1][c + 2][0] == "w":
                        moves.append(Move((r, c), (r + 1, c + 2), self.board))
                except:
                    pass
                try:
                    if self.board[r + 2][c + 1] == "--" or self.board[r + 2][c + 1][0] == "w":
                        moves.append(Move((r, c), (r + 2, c + 1), self.board))
                except:
                    pass
                try:
                    if self.board[r + 2][c - 1] == "--" or self.board[r + 2][c - 1][0] == "w":
                        moves.append(Move((r, c), (r + 2, c - 1), self.board))
                except:
                    pass
                try:
                    if self.board[r - 2][c - 1] == "--" or self.board[r - 2][c - 1][0] == "w":
                        moves.append(Move((r, c), (r - 2, c - 1), self.board))
                except:
                    pass
                try:
                    if self.board[r - 1][c - 2] == "--" or self.board[r - 1][c - 2][0] == "w":
                        moves.append(Move((r, c), (r - 1, c - 2), self.board))
                except:
                    pass
                try:
                    if self.board[r + 1][c - 2] == "--" or self.board[r + 1][c - 2][0] == "w":
                        moves.append(Move((r, c), (r + 1, c - 2), self.board))
                except:
                    pass
                try:
                    if self.board[r - 1][c + 1] == "--" or self.board[r - 1][c + 1][0] == "w":
                        moves.append(Move((r, c), (r - 1, c + 1), self.board))
                        try:
                            if self.board[r - 2][c + 2] == "--" or self.board[r - 2][c + 2][0] == "w":
                                moves.append(Move((r, c), (r - 2, c + 2), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r + 1][c + 1] == "--" or self.board[r + 1][c + 1][0] == "w":
                        moves.append(Move((r, c), (r + 1, c + 1), self.board))
                        try:
                            if self.board[r + 2][c + 2] == "--" or self.board[r + 2][c + 2][0] == "w":
                                moves.append(Move((r, c), (r + 2, c + 2), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r - 1][c - 1] == "--" or self.board[r - 1][c - 1][0] == "w":
                        moves.append(Move((r, c), (r - 1, c - 1), self.board))

                        try:
                            if self.board[r - 2][c - 2] == "--" or self.board[r - 2][c - 2][0] == "w":
                                moves.append(Move((r, c), (r - 2, c - 2), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r + 1][c - 1] == "--" or self.board[r + 1][c - 1][0] == "w":
                        moves.append(Move((r, c), (r + 1, c - 1), self.board))

                        try:
                            if self.board[r + 2][c - 2] == "--" or self.board[r + 2][c - 2][0] == "w":
                                moves.append(Move((r, c), (r + 2, c - 2), self.board))
                        except:
                            pass
                except:
                    pass

        moves.append(Move((r, c), (r, c), self.board))
    def getIdentityMoves(self,r,c,moves):
        if self.whiteToMove:
            if self.NarcissistorNot(r, c) == False:
                if self.board[r][c] == "wI":

                    a = 1
                    b = 1
                    d = 1
                    e = 1
                    try:
                        while self.board[r+a][c+1]=="--" or self.board[r+a][c+1][0]=="b":
                            moves.append(Move((r,c),(r+a,c+1),self.board))
                            if self.board[r + a][c+1][0] == "b":
                                break
                            a+=1

                    except:
                        pass
                    try:
                        if r-b > -1:
                            while (self.board[r-b][c+1]=="--" or self.board[r-b][c+1][0]=="b"):
                                moves.append(Move((r,c),(r-b,c+1),self.board))
                                if self.board[r - b][c+1][0] == "b":
                                    break
                                b+=1

                    except:
                        pass
                    try:
                        if c-1 > -1:
                            while (self.board[r+d][c-1]=="--" or self.board[r+d][c-1][0]=="b"):
                                moves.append(Move((r,c),(r+d,c-1),self.board))
                                if self.board[r + d][c-1][0] == "b":
                                    break
                                d+=1
                    except:
                        pass
                    try:
                        if (r-e > -1 and c-1 > -1):
                            while (self.board[r-e][c-1]=="--" or self.board[r-e][c-1][0]=="b"):
                                moves.append(Move((r,c),(r-e,c-1),self.board))
                                if self.board[r - e][c-1][0] == "b":
                                    break
                                e+=1

                    except:
                        pass
                else:

                    x = 1
                    y = 1
                    z = 1
                    t = 1
                    try:
                        while self.board[r+1][c+x] == "--" or self.board[r+1][c+x][0] == "b":
                            moves.append(Move((r, c), (r+1, c+x), self.board))
                            if self.board[r+1][c+x][0] == "b":
                                break
                            x += 1
                    except:
                        pass
                    try:
                        if c-y > -1:
                            while (self.board[r+1][c-y] == "--" or self.board[r+1][c-y][0] == "b"):
                                moves.append(Move((r, c), (r+1, c-y), self.board))
                                if self.board[r+1][c-y][0] == "b":
                                    break
                                y += 1
                    except:
                        pass
                    try:
                        if r-1 > -1:
                            while (self.board[r-1][c+z] == "--" or self.board[r-1][c+z][0] == "b"):
                                moves.append(Move((r, c), (r-1, c+z), self.board))
                                if self.board[r-1][c+z][0] == "b":
                                    break
                                z += 1
                    except:
                        pass
                    try:
                        if (c-t > -1 and r-1 > -1):
                            while (self.board[r-1][c-t] == "--" or self.board[r-1][c-t][0] == "b"):
                                moves.append(Move((r, c), (r-1, c-t), self.board))
                                if self.board[r-1][c-t][0] == "b":
                                    break
                                t += 1
                    except:
                        pass
        else:
            if self.NarcissistorNot(r, c) == False:
                if self.board[r][c] == "bI":

                    f = 1
                    g = 1
                    h = 1
                    i = 1
                    try:
                        while self.board[r + f][c + 1] == "--" or self.board[r + f][c+1][0] == "w":
                            moves.append(Move((r, c), (r + f, c+1), self.board))
                            if self.board[r + f][c + 1][0] == "w":
                                break
                            f += 1

                    except:
                        pass
                    try:
                        if r-g > -1:
                            while (self.board[r - g][c + 1] == "--" or self.board[r - g][c+1][0] == "w"):
                                moves.append(Move((r, c), (r - g, c+1), self.board))
                                if self.board[r - g][c + 1][0] == "w":
                                    break
                                g += 1
                    except:
                        pass
                    try:
                        if c-1 > -1:

                            while (self.board[r + h][c - 1] == "--" or self.board[r + h][c-1][0] == "w"):
                                moves.append(Move((r, c), (r + h, c-1), self.board))
                                if self.board[r + h][c - 1][0] == "w":
                                    break
                                h += 1

                    except:
                        pass
                    try:
                        if (r-i > -1 and c-1 > -1):
                            while (self.board[r - i][c - 1] == "--" or self.board[r - i][c-1][0] == "w"):
                                moves.append(Move((r, c), (r - i, c - 1), self.board))
                                if self.board[r - i][c-1][0] == "w":
                                    break
                                i += 1

                    except:
                        pass
                else:

                    k = 1
                    l = 1
                    m = 1
                    n = 1
                    try:
                        while self.board[r + 1][c + k] == "--" or self.board[r + 1][c + k][0] == "w":
                            moves.append(Move((r, c), (r + 1, c + k), self.board))
                            if self.board[r + 1][c + k][0] == "w":
                                break
                            k += 1
                    except:
                        pass
                    try:
                        if c-l > -1:
                            while (self.board[r + 1][c - l] == "--" or self.board[r + 1][c - l][0] == "w"):
                                moves.append(Move((r, c), (r + 1, c - l), self.board))
                                if self.board[r + 1][c - l][0] == "w":
                                    break
                                l += 1
                    except:
                        pass
                    try:
                        if r-1 > -1:
                            while (self.board[r - 1][c + m] == "--" or self.board[r - 1][c + m][0] == "w"):
                                moves.append(Move((r, c), (r - 1, c + m), self.board))
                                if self.board[r - 1][c + m][0] == "w":
                                    break
                                m += 1
                    except:
                        pass
                    try:
                        if (c-n > -1 and r-1 > -1):
                            while (self.board[r - 1][c - n] == "--" or self.board[r - 1][c - n][0] == "w"):
                                moves.append(Move((r, c), (r - 1, c - n), self.board))
                                if self.board[r - 1][c - n][0] == "w":
                                    break
                                n += 1
                    except:
                        pass

        moves.append(Move((r, c), (r, c), self.board))
    def getNarcissismMoves(self,r,c,moves):
        if self.whiteToMove:
            try:
                if self.board[r+1][c]=="--" or self.board[r+1][c][0]=="b":
                    moves.append(Move((r, c), (r + 1, c), self.board))
            except:
                pass
            try:
                if self.board[r+1][c+1]=="--" or self.board[r+1][c+1][0]=="b":
                    moves.append(Move((r, c), (r + 1, c+1), self.board))
            except:
                pass
            try:
                if c - 1 > -1:
                    if self.board[r+1][c-1]=="--" or self.board[r+1][c-1][0]=="b":
                        moves.append(Move((r, c), (r + 1, c-1), self.board))
            except:
                pass
            try:
                if r-1> -1:
                    if self.board[r-1][c]=="--" or self.board[r-1][c][0]=="b":
                        moves.append(Move((r, c), (r - 1, c), self.board))
            except:
                pass
            try:
                if r - 1 > -1 and c - 1 > -1 :
                    if self.board[r-1][c-1]=="--" or self.board[r-1][c-1][0]=="b":
                        moves.append(Move((r, c), (r - 1, c-1), self.board))
            except:
                pass
            try:
                if r - 1 > -1:
                    if self.board[r-1][c+1]=="--" or self.board[r-1][c+1][0]=="b":
                        moves.append(Move((r, c), (r - 1, c+1), self.board))
            except:
                pass
            try:
                if c - 1 > -1:
                    if self.board[r][c-1]=="--" or self.board[r][c-1][0]=="b":
                        moves.append(Move((r, c), (r, c-1), self.board))
            except:
                pass
            try:
                if self.board[r][c+1]=="--" or self.board[r][c+1][0]=="b":
                    moves.append(Move((r, c), (r, c+1), self.board))
            except:
                pass
        else:
            try:
                if self.board[r+1][c]=="--" or self.board[r+1][c][0]=="w":
                    moves.append(Move((r, c), (r + 1, c), self.board))
            except:
                pass
            try:
                if self.board[r+1][c+1]=="--" or self.board[r+1][c+1][0]=="w":
                    moves.append(Move((r, c), (r + 1, c+1), self.board))
            except:
                pass
            try:
                if c - 1 > -1:
                    if self.board[r+1][c-1]=="--" or self.board[r+1][c-1][0]=="w":
                        moves.append(Move((r, c), (r + 1, c-1), self.board))
            except:
                pass
            try:
                if r - 1 > -1:
                    if self.board[r-1][c]=="--" or self.board[r-1][c][0]=="w":
                        moves.append(Move((r, c), (r - 1, c), self.board))
            except:
                pass
            try:
                if r - 1 > -1 and c - 1 > -1:
                    if self.board[r-1][c-1]=="--" or self.board[r-1][c-1][0]=="w":
                        moves.append(Move((r, c), (r - 1, c-1), self.board))
            except:
                pass
            try:
                if r - 1 > -1:
                    if self.board[r-1][c+1]=="--" or self.board[r-1][c+1][0]=="w":
                        moves.append(Move((r, c), (r - 1, c+1), self.board))
            except:
                pass
            try:
                if c - 1 > -1:
                    if self.board[r][c-1]=="--" or self.board[r][c-1][0]=="w":
                        moves.append(Move((r, c), (r, c-1), self.board))
            except:
                pass
            try:
                if self.board[r][c+1]=="--" or self.board[r][c+1][0]=="w":
                    moves.append(Move((r, c), (r, c+1), self.board))
            except:
                pass
    def getSchizophreniaMoves(self,r,c,moves):
        if self.whiteToMove:
            if self.NarcissistorNot(r, c) == False:
                try:
                    if self.board[r-2][c+1] == "--" or self.board[r-2][c+1][0] == "b":
                        moves.append(Move((r,c),(r-2,c+1), self.board))
                except:
                    pass
                try:
                    if self.board[r-1][c+2] == "--" or self.board[r-1][c+2][0] == "b":
                        moves.append(Move((r,c),(r-1,c+2), self.board))
                except:
                    pass
                try:
                    if self.board[r+1][c+2] == "--" or self.board[r+1][c+2][0] == "b":
                        moves.append(Move((r,c),(r+1,c+2), self.board))
                except:
                    pass
                try:
                    if self.board[r+2][c+1] == "--" or self.board[r+2][c+1][0] == "b":
                        moves.append(Move((r,c),(r+2,c+1), self.board))
                except:
                    pass
                try:
                    if self.board[r+2][c-1] == "--" or self.board[r+2][c-1][0] == "b":
                        moves.append(Move((r,c),(r+2,c-1), self.board))
                except:
                    pass
                try:
                    if self.board[r-2][c-1] == "--" or self.board[r-2][c-1][0] == "b":
                        moves.append(Move((r,c),(r-2,c-1), self.board))
                except:
                    pass
                try:
                    if self.board[r-1][c-2] == "--" or self.board[r-1][c-2][0] == "b":
                        moves.append(Move((r,c),(r-1,c-2), self.board))
                except:
                    pass
                try:
                    if self.board[r+1][c-2] == "--" or self.board[r+1][c-2][0] == "b":
                        moves.append(Move((r,c),(r+1,c-2), self.board))
                except:
                    pass
                try:
                    if self.board[r+1][c] == "--" or self.board[r+1][c][0] == "b":
                        moves.append(Move((r,c),(r+1,c), self.board))
                        try:
                            if self.board[r + 2][c] == "--" or self.board[r + 2][c][0] == "b":
                                moves.append(Move((r, c), (r + 2, c), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r-1][c] == "--" or self.board[r-1][c][0] == "b":
                        moves.append(Move((r,c),(r-1,c), self.board))

                        try:
                            if self.board[r - 2][c] == "--" or self.board[r - 2][c][0] == "b":
                                moves.append(Move((r, c), (r - 2, c), self.board))
                        except:
                            pass
                except:
                    pass

                try:
                    if self.board[r][c+1] == "--" or self.board[r][c+1][0] == "b":
                        moves.append(Move((r,c),(r,c+1), self.board))

                        try:
                            if self.board[r][c+2] == "--" or self.board[r][c+2][0] == "b":
                                moves.append(Move((r, c), (r, c+2), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r][c-1] == "--" or self.board[r][c-1][0] == "b":
                        moves.append(Move((r,c),(r,c-1), self.board))

                        try:
                            if self.board[r][c-2] == "--" or self.board[r][c-2][0] == "b":
                                moves.append(Move((r, c), (r, c-2), self.board))
                        except:
                            pass
                except:
                    pass
        else:
            if self.NarcissistorNot(r, c) == False:
                try:
                    if self.board[r-2][c+1] == "--" or self.board[r-2][c+1][0] == "w":
                        moves.append(Move((r,c),(r-2,c+1), self.board))
                except:
                    pass
                try:
                    if self.board[r-1][c+2] == "--" or self.board[r-1][c+2][0] == "w":
                        moves.append(Move((r,c),(r-1,c+2), self.board))
                except:
                    pass
                try:
                    if self.board[r+1][c+2] == "--" or self.board[r+1][c+2][0] == "w":
                        moves.append(Move((r,c),(r+1,c+2), self.board))
                except:
                    pass
                try:
                    if self.board[r+2][c+1] == "--" or self.board[r+2][c+1][0] == "w":
                        moves.append(Move((r,c),(r+2,c+1), self.board))
                except:
                    pass
                try:
                    if self.board[r+2][c-1] == "--" or self.board[r+2][c-1][0] == "w":
                        moves.append(Move((r,c),(r+2,c-1), self.board))
                except:
                    pass
                try:
                    if self.board[r-2][c-1] == "--" or self.board[r-2][c-1][0] == "w":
                        moves.append(Move((r,c),(r-2,c-1), self.board))
                except:
                    pass
                try:
                    if self.board[r-1][c-2] == "--" or self.board[r-1][c-2][0] == "w":
                        moves.append(Move((r,c),(r-1,c-2), self.board))
                except:
                    pass
                try:
                    if self.board[r+1][c-2] == "--" or self.board[r+1][c-2][0] == "w":
                        moves.append(Move((r,c),(r+1,c-2), self.board))
                except:
                    pass
                try:
                    if self.board[r+1][c] == "--" or self.board[r+1][c][0] == "w":
                        moves.append(Move((r,c),(r+1,c), self.board))
                        try:
                            if self.board[r + 2][c] == "--" or self.board[r + 2][c][0] == "w":
                                moves.append(Move((r, c), (r + 2, c), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r-1][c] == "--" or self.board[r-1][c][0] == "w":
                        moves.append(Move((r,c),(r-1,c), self.board))

                        try:
                            if self.board[r - 2][c] == "--" or self.board[r - 2][c][0] == "w":
                                moves.append(Move((r, c), (r - 2, c), self.board))
                        except:
                            pass
                except:
                    pass

                try:
                    if self.board[r][c+1] == "--" or self.board[r][c+1][0] == "w":
                        moves.append(Move((r,c),(r,c+1), self.board))

                        try:
                            if self.board[r][c+2] == "--" or self.board[r][c+2][0] == "w":
                                moves.append(Move((r, c), (r, c+2), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r][c-1] == "--" or self.board[r][c-1][0] == "w":
                        moves.append(Move((r,c),(r,c-1), self.board))

                        try:
                            if self.board[r][c-2] == "--" or self.board[r][c-2][0] == "w":
                                moves.append(Move((r, c), (r, c-2), self.board))
                        except:
                            pass
                except:
                    pass
        moves.append(Move((r, c), (r, c), self.board))
    def getBipolarMoves(self,r,c,moves):
        if self.whiteToMove:
            if self.NarcissistorNot(r, c) == False:
                try:
                    if self.board[r-1][c+1] == "--" or self.board[r-1][c+1][0] == "b":
                        moves.append(Move((r,c),(r-1,c+1), self.board))
                        try:
                            if self.board[r - 2][c + 2] == "--" or self.board[r - 2][c + 2][0] == "b":
                                moves.append(Move((r, c), (r - 2, c + 2), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r+1][c+1] == "--" or self.board[r+1][c+1][0] == "b":
                        moves.append(Move((r,c),(r+1,c+1), self.board))
                        try:
                            if self.board[r + 2][c + 2] == "--" or self.board[r + 2][c + 2][0] == "b":
                                moves.append(Move((r, c), (r + 2, c + 2), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r-1][c-1] == "--" or self.board[r-1][c-1][0] == "b":
                        moves.append(Move((r,c),(r-1,c-1), self.board))

                        try:
                            if self.board[r - 2][c - 2] == "--" or self.board[r - 2][c - 2][0] == "b":
                                moves.append(Move((r, c), (r - 2, c - 2), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r+1][c-1] == "--" or self.board[r+1][c-1][0] == "b":
                        moves.append(Move((r,c),(r+1,c-1), self.board))

                        try:
                            if self.board[r + 2][c - 2] == "--" or self.board[r + 2][c - 2][0] == "b":
                                moves.append(Move((r, c), (r + 2, c - 2), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r+1][c] == "--" or self.board[r+1][c][0] == "b":
                        moves.append(Move((r,c),(r+1,c), self.board))
                        try:
                            if self.board[r + 2][c] == "--" or self.board[r + 2][c][0] == "b":
                                moves.append(Move((r, c), (r + 2, c), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r-1][c] == "--" or self.board[r-1][c][0] == "b":
                        moves.append(Move((r,c),(r-1,c), self.board))

                        try:
                            if self.board[r - 2][c] == "--" or self.board[r - 2][c][0] == "b":
                                moves.append(Move((r, c), (r - 2, c), self.board))
                        except:
                            pass
                except:
                    pass

                try:
                    if self.board[r][c+1] == "--" or self.board[r][c+1][0] == "b":
                        moves.append(Move((r,c),(r,c+1), self.board))

                        try:
                            if self.board[r][c+2] == "--" or self.board[r][c+2][0] == "b":
                                moves.append(Move((r, c), (r, c+2), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r][c-1] == "--" or self.board[r][c-1][0] == "b":
                        moves.append(Move((r,c),(r,c-1), self.board))

                        try:
                            if self.board[r][c-2] == "--" or self.board[r][c-2][0] == "b":
                                moves.append(Move((r, c), (r, c-2), self.board))
                        except:
                            pass
                except:
                    pass
        else:
            if self.NarcissistorNot(r, c) == False:
                try:
                    if self.board[r-1][c+1] == "--" or self.board[r-1][c+1][0] == "w":
                        moves.append(Move((r,c),(r-1,c+1), self.board))

                        try:
                            if self.board[r - 2][c + 2] == "--" or self.board[r - 2][c + 2][0] == "w":
                                moves.append(Move((r, c), (r - 2, c + 2), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r+1][c+1] == "--" or self.board[r+1][c+1][0] == "w":
                        moves.append(Move((r,c),(r+1,c+1), self.board))

                        try:
                            if self.board[r + 2][c + 2] == "--" or self.board[r + 2][c + 2][0] == "w":
                                moves.append(Move((r, c), (r + 2, c + 2), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r-1][c-1] == "--" or self.board[r-1][c-1][0] == "w":
                        moves.append(Move((r,c),(r-1,c-1), self.board))

                        try:
                            if self.board[r - 2][c - 2] == "--" or self.board[r - 2][c - 2][0] == "w":
                                moves.append(Move((r, c), (r - 2, c - 2), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r+1][c-1] == "--" or self.board[r+1][c-1][0] == "w":
                        moves.append(Move((r,c),(r+1,c-1), self.board))

                        try:
                            if self.board[r + 2][c - 2] == "--" or self.board[r + 2][c - 2][0] == "w":
                                moves.append(Move((r, c), (r + 2, c - 2), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r+1][c] == "--" or self.board[r+1][c][0] == "w":
                        moves.append(Move((r,c),(r+1,c), self.board))

                        try:
                            if self.board[r + 2][c] == "--" or self.board[r + 2][c][0] == "w":
                                moves.append(Move((r, c), (r + 2, c), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r-1][c] == "--" or self.board[r-1][c][0] == "w":
                        moves.append(Move((r,c),(r-1,c), self.board))

                        try:
                            if self.board[r - 2][c] == "--" or self.board[r - 2][c][0] == "w":
                                moves.append(Move((r, c), (r - 2, c), self.board))
                        except:
                            pass
                except:
                    pass

                try:
                    if self.board[r][c+1] == "--" or self.board[r][c+1][0] == "w":
                        moves.append(Move((r,c),(r,c+1), self.board))

                        try:
                            if self.board[r][c+2] == "--" or self.board[r][c+2][0] == "w":
                                moves.append(Move((r, c), (r, c+2), self.board))
                        except:
                            pass
                except:
                    pass
                try:
                    if self.board[r][c-1] == "--" or self.board[r][c-1][0] == "w":
                        moves.append(Move((r,c),(r,c-1), self.board))
                        try:
                            if self.board[r][c-2] == "--" or self.board[r][c-2][0] == "w":
                                moves.append(Move((r, c), (r, c-2), self.board))
                        except:
                            pass
                except:
                    pass

class Move():
    ranksToRows = {"1":7, "2": 6, "3": 5, "4": 4, "5":3, "6": 2, "7":1}
    rowsToRanks = {v: k for k, v in ranksToRows.items()}
    filesToCols = {"a":0, "b": 1, "c": 2, "d": 3, "e": 4, "f": 5, "g": 6, "h": 7}
    colsToFiles = {v: k for k, v in filesToCols.items()}

    def __init__(self, StartSq, EndSq, board):
        self.startRow = StartSq[0]
        self.startCol = StartSq[1]
        self.endRow = EndSq[0]
        self.endCol = EndSq[1]
        self.pieceMoved = board[self.startRow][self.startCol]
        self.pieceCaptured = board[self.endRow][self.endCol]
        self.MoveId = self.startRow * 1000 + self.startCol * 100 + self.endRow * 10 + self.endCol
    def __eq__(self, other):
        if isinstance(other, Move):
            return self.MoveId == other.MoveId
        return False

    def getCreaNotation(self):
        return self.getRankFile(self.startRow, self.startCol) + self.getRankFile(self.endRow, self.endCol)
    def getRankFile(self,r,c):
        return self.colsToFiles[c] + self.rowsToRanks[r]