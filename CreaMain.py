import pygame as p
from CreaEngine import GameState, Move
from PIL import Image
windoWidth = windowHeight= 2048
WIDTH = HEIGHT = 512
HEIGHT_2 = 128
DIMENSION = 8
SQ_SIZE = HEIGHT // DIMENSION
MAX_FPS = 30
IMAGES = {}
IMAGES_2 = {}

#arrange = p.display.set_mode((WIDTH, HEIGHT_2))
def load_images():
    pieces = ["bB", "bN", "bS", "bd", "bI", "bO", "bdx","bIx",
              "wB", "wN", "wS", "wd", "wI", "wO", "wdx", "wIx"]
    for piece in pieces:
        IMAGES[piece] = p.transform.scale(p.image.load("Images/" + piece + ".png"), (SQ_SIZE,SQ_SIZE))
    pass
def main():
    p.init()
    screen = p.display.set_mode((WIDTH,HEIGHT+64))
    clock = p.time.Clock()
    gs = GameState()
    screen.fill(p.Color("white"))
    validMoves = gs.getValidMoves()
    moveMade = False
    animate = False
    load_images()
    running = True
    SQ_SELECTED = ()
    player_clicks = []
    gameOver = False

    while running:
        p.display.update()
        for e in p.event.get():
            if e.type == p.QUIT:
                running = False
            elif e.type == p.MOUSEBUTTONDOWN:
                if gameOver == False:
                    location = p.mouse.get_pos()
                    if location[1]<512:
                        col = location[0]//SQ_SIZE
                        row = location[1]//SQ_SIZE
                        if SQ_SELECTED == (row, col):
                            SQ_SELECTED = (row, col)
                            player_clicks.append(SQ_SELECTED)
                        else:
                            SQ_SELECTED = (row, col)
                            player_clicks.append(SQ_SELECTED)
                        if len(player_clicks)==2:
                            print(player_clicks)
                            move = Move(player_clicks[0], player_clicks[1], gs.board)
                            if move in validMoves:
                                gs.MakeMove(move)
                                animate = True
                                moveMade = True
                            SQ_SELECTED = ()
                            player_clicks = []
            elif e.type == p.KEYDOWN:
                if e.key == p.K_z:
                    gs.UndoMove()
                    animate = False
                    moveMade = True
                if e.key == p. K_r:

                    gs = GameState()
                    validMoves = gs.getValidMoves()
                    moveMade = False
                    animate = False
                    SQ_SELECTED = ()
                    player_clicks = []
                if e.key == p.K_o:
                    location = p.mouse.get_pos()
                    if location[1] < 512:
                        col = location[0] // SQ_SIZE
                        row = location[1] // SQ_SIZE
                        move = Move((row, col), (row, col), gs.board)
                        gs.putPieces(move, "o")
                        moveMade = True
                        animate = False
                        SQ_SELECTED = ()
                        player_clicks = []
                if e.key == p.K_s:
                    location = p.mouse.get_pos()
                    if location[1] < 512:
                        col = location[0] // SQ_SIZE
                        row = location[1] // SQ_SIZE
                        move = Move((row, col), (row, col), gs.board)
                        gs.putPieces(move, "s")
                        moveMade = True
                        animate = False
                        SQ_SELECTED = ()
                        player_clicks = []
                if e.key == p.K_n:
                    location = p.mouse.get_pos()
                    if location[1] < 512:
                        col = location[0] // SQ_SIZE
                        row = location[1] // SQ_SIZE
                        move = Move((row, col), (row, col), gs.board)
                        gs.putPieces(move, "n")
                        moveMade = True
                        animate = False
                        SQ_SELECTED = ()
                        player_clicks = []
                if e.key == p.K_b:
                    location = p.mouse.get_pos()
                    if location[1] < 512:
                        col = location[0] // SQ_SIZE
                        row = location[1] // SQ_SIZE
                        move = Move((row,col), (row,col), gs.board)
                        gs.putPieces(move, "b")
                        moveMade = True
                        animate = False
                        SQ_SELECTED = ()
                        player_clicks = []
        if moveMade:
            if animate:
                animate_moves(gs.moveLog[-1],screen, gs.board, clock)
            validMoves = gs.getValidMoves()
            moveMade = False
            animate = False
        drawGameState(screen,gs, validMoves, SQ_SELECTED)
        if gs.Psychamenos:
            gameOver = True
            if gs.whiteToMove:
                drawText(screen, "Black wins by Psychamenos")
            else:
                drawText(screen, "White wins by Psychamenos")
        if gs.Psycheros:
            gameOver = True
            drawText(screen, "Psycheros")

        clock.tick(MAX_FPS)
        p.display.flip()

def drawText(screen, text):
    font = p.font.SysFont("Helvatica", 32, False, False)
    textObject = font.render(text, 0, p.Color("Black"))
    textLocation = p.Rect(0, 0, WIDTH, HEIGHT).move(WIDTH/2 - textObject.get_width()/2, HEIGHT/2 - textObject.get_height()/2)
    screen.blit(textObject, textLocation)

def blit_alpha(target, source, location, opacity):
    x = location[0]
    y = location[1]
    temp = p.Surface((source.get_width(), source.get_height())).convert()
    temp.blit(target, (-x, -y))
    temp.blit(source, (0, 0))
    temp.set_alpha(opacity)
    target.blit(temp, location)
def drawArrangement(screen,gs):
    screen.blit(IMAGES["wN"], p.Rect(0*SQ_SIZE, 8*SQ_SIZE, SQ_SIZE,SQ_SIZE))
    screen.blit(IMAGES["wO"], p.Rect(1 * SQ_SIZE, 8 * SQ_SIZE, SQ_SIZE, SQ_SIZE))
    screen.blit(IMAGES["wS"], p.Rect(2 * SQ_SIZE, 8 * SQ_SIZE, SQ_SIZE, SQ_SIZE))
    screen.blit(IMAGES["wB"], p.Rect(3 * SQ_SIZE, 8 * SQ_SIZE, SQ_SIZE, SQ_SIZE))
    screen.blit(IMAGES["bN"], p.Rect(4 * SQ_SIZE, 8 * SQ_SIZE, SQ_SIZE, SQ_SIZE))
    screen.blit(IMAGES["bO"], p.Rect(5 * SQ_SIZE, 8 * SQ_SIZE, SQ_SIZE, SQ_SIZE))
    screen.blit(IMAGES["bS"], p.Rect(6 * SQ_SIZE, 8 * SQ_SIZE, SQ_SIZE, SQ_SIZE))
    screen.blit(IMAGES["bB"], p.Rect(7 * SQ_SIZE, 8 * SQ_SIZE, SQ_SIZE, SQ_SIZE))
    opacer = p.Surface((512,128))
    opacer.fill(p.Color("White"))
    opacer.set_alpha(170)
    screen.blit(opacer,p.Rect(0*SQ_SIZE, 8*SQ_SIZE, SQ_SIZE*8,SQ_SIZE*2))
    #print("why not")
    font = p.font.SysFont("Helvatica", 32, False, False)
    textObject = font.render(str(gs.wN), 0, p.Color("Black"))
    textLocation = p.Rect(0, 512, 64, 64).move(64 / 2 - textObject.get_width() / 2,
                                                    64 / 2 - textObject.get_height() / 2)
    screen.blit(textObject, textLocation)
    textObject = font.render(str(gs.wO), 0, p.Color("Black"))
    textLocation = p.Rect(64, 512, 64, 64).move(64 / 2 - textObject.get_width() / 2,
                                               64 / 2 - textObject.get_height() / 2)
    screen.blit(textObject, textLocation)
    textObject = font.render(str(gs.wS), 0, p.Color("Black"))
    textLocation = p.Rect(128, 512, 64, 64).move(64 / 2 - textObject.get_width() / 2,
                                               64 / 2 - textObject.get_height() / 2)
    screen.blit(textObject, textLocation)
    textObject = font.render(str(gs.wB), 0, p.Color("Black"))
    textLocation = p.Rect(192, 512, 64, 64).move(64 / 2 - textObject.get_width() / 2,
                                               64 / 2 - textObject.get_height() / 2)
    screen.blit(textObject, textLocation)
    textObject = font.render(str(gs.bN), 0, p.Color("Black"))
    textLocation = p.Rect(256, 512, 64, 64).move(64 / 2 - textObject.get_width() / 2,
                                               64 / 2 - textObject.get_height() / 2)
    screen.blit(textObject, textLocation)
    textObject = font.render(str(gs.bO), 0, p.Color("Black"))
    textLocation = p.Rect(320, 512, 64, 64).move(64 / 2 - textObject.get_width() / 2,
                                                64 / 2 - textObject.get_height() / 2)
    screen.blit(textObject, textLocation)
    textObject = font.render(str(gs.bS), 0, p.Color("Black"))
    textLocation = p.Rect(384, 512, 64, 64).move(64 / 2 - textObject.get_width() / 2,
                                                 64 / 2 - textObject.get_height() / 2)
    screen.blit(textObject, textLocation)
    textObject = font.render(str(gs.bB), 0, p.Color("Black"))
    textLocation = p.Rect(448, 512, 64, 64).move(64 / 2 - textObject.get_width() / 2,
                                                 64 / 2 - textObject.get_height() / 2)
    screen.blit(textObject, textLocation)


def highlight_squares(screen, gs, validMoves, SQ_SELECTED):
    if SQ_SELECTED != ():
        r,c = SQ_SELECTED
        if gs.board[r][c][0] == ("w" if gs.whiteToMove else "b"):
            s = p.Surface((SQ_SIZE,SQ_SIZE))
            s.set_alpha(100)
            s.fill(p.Color("red"))
            screen.blit(s, (c*SQ_SIZE, r*SQ_SIZE))
            s.fill(p.Color("blue"))
            for move in validMoves:
                if move.startRow == r and move.startCol == c :
                    screen.blit(s, (move.endCol*SQ_SIZE, move.endRow*SQ_SIZE))
def drawGameState(screen, gs, validMoves, SQ_SELECTED):
    drawBoard(screen)
    highlight_squares(screen, gs, validMoves, SQ_SELECTED)
    drawPieces(screen, gs.board)
    drawArrangement(screen, gs)
def drawBoard(screen):
    global colors
    colors = [p.Color("white"), p.Color("#31751C")]
    for r in range(DIMENSION):
        for c in range(DIMENSION):
            color = colors[(r+c)%2]
            p.draw.rect(screen,color,p.Rect(c*SQ_SIZE, r*SQ_SIZE, SQ_SIZE,SQ_SIZE))
def drawPieces(screen,board):
    for r in range(DIMENSION):
        for c in range(DIMENSION):
            piece = board[r][c]
            if piece != "--":
                screen.blit(IMAGES[piece], p.Rect(c*SQ_SIZE, r*SQ_SIZE, SQ_SIZE,SQ_SIZE))
def animate_moves(move, screen, board, clock):
    global colors
    dR = move.endRow - move.startRow
    dC = move.endCol - move.startCol
    if dR == 0 and dC == 0:
        return
    framePerSquare = 10
    frameCount = (abs(dR) + abs(dC))*framePerSquare
    for frame in range(frameCount+1):
        r, c = (move.startRow+dR*frame/frameCount, move.startCol+dC*frame/frameCount)
        drawBoard(screen)
        drawPieces(screen,board)
        color = colors[(move.endRow + move.endCol) % 2]
        endSquare = p.Rect(move.endCol*SQ_SIZE, move.endRow*SQ_SIZE, SQ_SIZE, SQ_SIZE)
        p.draw.rect(screen, color, endSquare)
        if move.pieceCaptured != "--":
            screen.blit(IMAGES[move.pieceCaptured], endSquare)
        screen.blit(IMAGES[move.pieceMoved], p.Rect(c*SQ_SIZE, r*SQ_SIZE, SQ_SIZE, SQ_SIZE))
        p.display.flip()
        clock.tick(60)
main()
