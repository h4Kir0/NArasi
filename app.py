# Importing the needed libraries
import pygame as pg
from random import choice

N = 4

# Defining global variables.
solutions = []
routes = []


# Defining global constants.
WHITE = (255,255,255)
BLACK = (0,0,0)

# Defining global constants for the chessboard grid line positions.
X1 = 440
X2 = 840
Y1 = 150
Y2 = 550

ROWD = (Y2-Y1)//N
COLD = (X2-X1)//N

# Defining a constant list of lists for inital, explanatory, challange and later dialogues, and hints as parts.
PARTS = [
    ["Name: NArasi  Age:17\nOccupation: Algorithmist [ENTER]", "Hello, Arivuththedan. How is your day?", "Wonderful to hear; my day has been quite delightful as well.", 
    "And as I promised, I will give you an explanation of a simple algorithm...", "Thus we can solve the N-Queens problem."],

    ["We shall start with a breif explanation:","A solution is found when N queens occupy the NxN chessboard.", "A queen cannot occupy the same row or column as another queen.", 
    "A queen cannot occupy the main diagonal and the anit-diagonal of another queen."],

    ["We are going to do the 4-Queens problem, thus here is a 4x4 chessboard.", "A queen can be placed here.", 
    "Here.", "As there are no possible moves left.", "We backtrack.", "Even more.", "We have found a solution."],
    
    ["It is a simple but powerful algorthm...", "That even a machine with moderate capabilites can follow.", "As for our next undertaking.",
    "There are 2 solutions for the 4-Queens problem.", "We have found one; I challange you to find the other."],

    ["Your move[Use Your Mouse]", "This move might not be possible.", "We have torrden this path already.", "Great job![Enter]"],

    ["You are quite the learner.", "I will formulate a greater challange.", "Unitl then..."]
]

def main():
    # Initializing pygame.
    pg.init()
    screen = pg.display.set_mode((1280,720))
    pg.display.set_caption("NArasi")
    running = True

    # Initializing the clock.
    clock = pg.time.Clock()

    # Initialzing the font.
    font = pg.font.Font("assets/fonts/VT323-Regular.ttf",35)

    # Getting the needed sprites and sprite sheets
    NArasiSpriteSheet = pg.image.load("assets/sprites/NArasi.png").convert_alpha()
    dBoxLR = pg.image.load("assets/sprites/dialogueBox{left&right}.png")
    dBoxTB = pg.image.load("assets/sprites/dialogueBox{top&bottom}.png")
    dBoxC = pg.image.load("assets/sprites/dialogueBox{corner}.png")
    wQueen = pg.image.load("assets/sprites/queen{white}.png")
    bQueen = pg.image.load("assets/sprites/queen{black}.png").convert_alpha()


    # Solving the N-queens problem.
    Nqueens(N)

    # Turining the NArasi spritesheet into a list of sprites.
    NArasiSprite = getSprite(NArasiSpriteSheet, 40, 40, end=3, scale=10)

    # Getting the ticks.
    lastUpdate = pg.time.get_ticks()

    # Variables need for blinking animation.
    bCooldown = 1800
    bTime = 400

    # Variables need for talking animation.
    sCooldown = 100
    sPause = 70
    talkC = 0

    # Defining the needed variables.
    frame = 0

    # For NArasi's dialogues.
    sentence = 0 
    part = 0
    dialogues = PARTS[part]
    resent = sentence

    # For dialogue effects.
    counter = 0
    speed = 6

    # For NArasi's moves.
    route = 0
    moves = [-1]*N

    # Defining a variable to keep track of the number of backtrack for specific dialogue.
    btm = 0

    # For player's move.
    mouseClick = None

    while running:
        # Getting the current time.
        currentTime = pg.time.get_ticks()

        # Checking if the enter key is pressed.
        keys = pg.key.get_just_pressed()
        if  keys[pg.K_RETURN]:
            screen.fill(BLACK)
            sentence += 1
            counter = 0
            talkC = 0

            # Modifying NArasi's dialogue for part two.
            if part == 2:
                if (route < len(routes) and 0 < sentence):
                    move = routes[route]
                    action = move[0]
                    c = move[1]
                    r = move[2]

                    if action == "+":
                        if btm != 0 or r == 0:
                            sentence = 1
                        else:
                            sentence = 2
                        route += 1
                        moves[r]  = c

                        btm = 0
                    else:
                        if btm == 0:
                            sentence = 3
                            btm += 1
                        else:
                            if sentence > 4:
                                sentence = 5
                                btm += 1

                            route += 1
                            moves[r] = -1
                elif sentence < 6:
                    sentence = 6

        # Modifying NArasi's dialgoues for part 4.
        if (part == 4 and sentence <= 3):
            sentence = resent
            if mouseClick is not None and sentence < 3:
                pos = getPos(mouseClick)
                mouseClick = None
                c = pos[0]
                r = pos[1]

                if (0 <= r < N and 0<= c < N):
                    if moves[r] == c:
                        sentence = 0
                        moves[r] = -1
                    elif safe(moves, c, r):
                        sentence = 0
                        moves[r] = c
                    else:
                        sentence = 1
            elif moves != solutions[0] and moves in solutions:
                    sentence = 3
            elif moves == solutions[0] and sentence != 1:
                sentence = 2
            screen.fill(BLACK)
            resent = sentence
            

        # Changing the part if the last dilagoue has been displayed.
        if sentence == len(dialogues):
            screen.fill(BLACK)
            moves = [-1]*N
            sentence = 0
            part += 1

            # If the final part is done, then the game ends. 
            if part != len(PARTS):
                dialogues = PARTS[part]
            else:
                break

        # Animating the dialogue.
        sent = dialogues[sentence]

        if part == 0 and sentence == 0:
            dial = sent
            talkC = len(sent)
        else:
            dial = getDialChuck(sent, counter, speed)
        text = font.render(dial, False, WHITE, wraplength=490)

        if counter//speed < len(sent):
            counter += 1
        screen.blit(text, (398,580))

        if talkC < len(sent):
            if currentTime - lastUpdate >= sCooldown:
                frame = 0
                if currentTime - lastUpdate >= bCooldown and frame != 2:
                    frame = 2
                lastUpdate = currentTime
            elif frame != 1 and currentTime - lastUpdate >= sPause:
                frame = 1
                lastUpdate = currentTime
            talkC += 1


        if part == 2 or part == 4:
            # Drawing the chessboard and placing the queens.
            drawChessBoard(screen, N)
            placeQueens(screen, moves, wQueen, bQueen)
        else:

            # Displaying the opened-eye sprite if the randomly choose--bTime--seconds has passed.
            if frame != 0 and currentTime - lastUpdate >= bTime:
                frame = 0
                lastUpdate = currentTime

                bTime = choice([150,200,250,300,350, 400])

            # Displaying the closed-eyed sprite if a certain--bCooldowm--seconds has passed.
            if frame != 2 and currentTime - lastUpdate >= bCooldown:
                frame = 2
                lastUpdate = currentTime

            # Updating NArasi's sprite.
            screen.blit(NArasiSprite[frame], (440,160))


        # Checking events
        for event in pg.event.get():

            # Stopping the loop if the quit button has been clicked.
            if event.type == pg.QUIT:
                running = False

            # Checking if the left mouse button has been clicked.
            if part == 4 and event.type == pg.MOUSEBUTTONDOWN and event.button == 1:

                # Getting the position of said mouse click
                mouseClick = pg.mouse.get_pos()

        # Drawing the dialogue box.
        drawDB(screen, dBoxLR, dBoxTB, dBoxC)

        # Updating the frame.
        pg.display.flip()

        # Setting the maximum framerate to be 60 fps.
        clock.tick(60)


    pg.quit()

# Defining the N-Queens solver.
def Nqueens(N, queens=[]):
    lenQ = len(queens)
    lenS = len(solutions)

    if lenQ == N:
        solutions.append(queens.copy())
        return
    for col in range(N):
        if safe(queens, col):
            if not lenS:
                routes.append(("+",col, lenQ))

            queens.append(col)
            Nqueens(N, queens)
            rem = queens.pop()

            lenS = len(solutions)
            if not lenS:
                routes.append(("-", rem, lenQ))

# Defining a function to check if a move is safe.
def safe(queens, col, row=None):
    lenQ = len(queens)
    if row is None:
        row = lenQ

    for qrow in range(lenQ):
        qcol = queens[qrow]
        if qcol == -1:
            continue

        if col == qcol:
            return False

        if abs(col - qcol) == abs(row - qrow):
            return False

    return True

# A function to turn the spritesheet into individual frames.
def getSprite(surface, width, height, end, start = 0, scale = 1):
    images = []

    for frame in range(start, end):
        image = pg.Surface((width, height)).convert_alpha()
        image.blit(surface, (0,0), ((frame * width), 0, width, height))
        image = pg.transform.scale(image, (width * scale, height * scale))


        images.append(image)
    return images

# A function to draw the chessboard.
def drawChessBoard(surface, N):

    # Drawing the grids
    for rc in range(N+1):

        pg.draw.line(surface, WHITE, (X1, (Y1 + rc*ROWD)), (X2, (Y1 + rc*ROWD)))
        pg.draw.line(surface, WHITE, ((X1 + rc*COLD), Y1), ((X1+ rc*COLD), Y2))

    # Drawing the chessboard pattern
    for r in range(N):
        for c in range(N):
            if (r+c) % 2 == 0:
                x = X1 + c*COLD
                y = Y1 + r*ROWD

                pg.draw.rect(surface, WHITE, pg.Rect((x,y,COLD, ROWD)))

# Defining a function to place all the queens in the moves, on the chessboard.
def placeQueens(surface, moves, wQueen, bQueen):
    scale = 0.8*ROWD
    wQueen = pg.transform.scale(wQueen, (scale,scale))
    bQueen = pg.transform.scale(bQueen, (scale,scale))

    for m in range(len(moves)):
        c = moves[m]
        if c != -1:
            r = m

            if (r+c) % 2 == 0:
                queen = bQueen
            else:
                queen = wQueen

            surface.blit(queen, (X1 + (c+0.1)*ROWD, Y1 + (r+0.1)*COLD))

# Get column and row of the queen based on the player's mouse click position.
def getPos(pos):
    col = (pos[0] - X1)//COLD
    row = (pos[1]-Y1)//ROWD

    return (col, row)

# A function that return the chunck of dialogue that is to be displayed.
def getDialChuck(sent, counter, speed):
    dial = " ".join(sent.split(" ")[:counter//speed])
    return dial

# A function to draw the dialogue box.
def drawDB(surface, dBoxLR, dBoxTB, dBoxC):
    for s in range(2):
        surface.blit(dBoxLR, ((385 + 511*s), 565))
        surface.blit(dBoxTB, (385, (560 + 140*s)))
        surface.blit(dBoxC, (383, (558 + 140*s)))
        surface.blit(dBoxC, (894, (558 + 140*s)))

main()