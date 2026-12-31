import pygame, sys

pygame.init()

SCREEN = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Menu")

BG = pygame.image.load(r"assets/images/main_bg.jpg")
BG = pygame.transform.scale(BG, (1280, 720))

class Button():
    def __init__(self, image, pos, text_input, font, base_color, hovering_color):
        self.image = image
        self.x_pos = pos[0]
        self.y_pos = pos[1]
        self.font = font
        self.base_color, self.hovering_color = base_color, hovering_color
        self.text_input = text_input
        self.text = self.font.render(self.text_input, True, self.base_color)
        if self.image is None:
            self.image = self.text
        self.rect = self.image.get_rect(center=(self.x_pos, self.y_pos))
        self.text_rect = self.text.get_rect(center=(self.x_pos, self.y_pos))

    def update(self, screen):
        if self.image is not None:
            screen.blit(self.image, self.rect)
        screen.blit(self.text, self.text_rect)

    def checkForInput(self, position):
        if position[0] in range(self.rect.left, self.rect.right) and position[1] in range(self.rect.top, self.rect.bottom):
            return True
        return False

    def changeColor(self, position):
        if position[0] in range(self.rect.left, self.rect.right) and position[1] in range(self.rect.top, self.rect.bottom):
            self.text = self.font.render(self.text_input, True, self.hovering_color)
        else:
            self.text = self.font.render(self.text_input, True, self.base_color)

def get_font(size): 
    return pygame.font.Font(r"assets/fonts/font1.ttf", size)

def play():    
    import random, pygame

    from pygame import mixer
    mixer.init()
    mixer.music.load(r'assets/audio/tetris.mp3')
    mixer.music.set_volume(0.2)

    colors = [
        (231, 76, 60), (142, 68, 173), (52, 152, 219), (52, 73, 94),
        (211, 84, 0), (243, 156, 18), (241, 196, 15), (39, 174, 96),
        (22, 160, 133), (25, 171, 0), (93, 173, 226), (251, 137, 240), 
        (255, 0, 134), (255, 0, 0), (16, 0, 255), (73, 0, 181)
    ]

    class Figure:
        x = 0
        y = 0

        figures = [
            [[1, 5, 9, 13], [4, 5, 6, 7]],
            [[4, 5, 9, 10], [2, 6, 5, 9]],
            [[6, 7, 9, 10], [1, 5, 6, 10]],
            [[1, 2, 5, 9], [0, 4, 5, 6], [1, 5, 9, 8], [4, 5, 6, 10]],
            [[1, 2, 6, 10], [5, 6, 7, 9], [2, 6, 10, 11], [3, 5, 6, 7]],
            [[1, 4, 5, 6], [1, 4, 5, 9], [4, 5, 6, 9], [1, 5, 6, 9]],
            [[1, 2, 5, 6]],
        ]

        def __init__(self, x, y):
            self.x = x
            self.y = y
            self.type = random.randint(0, len(self.figures) - 1)
            self.color = random.randint(1, len(colors) - 1)
            self.rotation = 0

        def image(self):
            return self.figures[self.type][self.rotation]

        def rotate(self):
            self.rotation = (self.rotation + 1) % len(self.figures[self.type])

    def strt():
        mixer.music.play(-1)
        class Tetris:
            level = 1
            score = 0
            linecount = 0
            state = "start"
            field = []
            height = 0
            width = 0
            x = 700
            y = 60
            zoom = 20
            figure = None

            def __init__(self, height, width):
                self.height = height
                self.width = width
                self.field = []
                self.score = 0
                self.linecount = 0
                self.state = "start"
                for i in range(height):
                    new_line = []
                    for j in range(width):
                        new_line.append(0)
                    self.field.append(new_line)

            def new_figure(self):
                self.figure = Figure(3, 0)

            def intersects(self):
                intersection = False
                for i in range(4):
                    for j in range(4):
                        if i * 4 + j in self.figure.image():
                            if i + self.figure.y > self.height - 1 or \
                                    j + self.figure.x > self.width - 1 or \
                                    j + self.figure.x < 0 or \
                                    self.field[i + self.figure.y][j + self.figure.x] > 0:
                                intersection = True
                return intersection

            def break_lines(self):
                lines = 0
                for i in range(1, self.height):
                    zeros = 0
                    for j in range(self.width):
                        if self.field[i][j] == 0:
                            zeros += 1
                    if zeros == 0:
                        lines += 1
                        for i1 in range(i, 1, -1):
                            for j in range(self.width):
                                self.field[i1][j] = self.field[i1 - 1][j]
                self.score += (lines ** 2) * 10
                self.linecount += lines

            def freeze(self):
                for i in range(4):
                    for j in range(4):
                        if i * 4 + j in self.figure.image():
                            self.field[i + self.figure.y][j + self.figure.x] = self.figure.color
                self.break_lines()
                self.new_figure()
                if self.intersects():
                    self.state = "gameover"

            def go_side(self, dx):
                old_x = self.figure.x
                self.figure.x += dx
                if self.intersects():
                    self.figure.x = old_x

            def go_down(self):
                self.figure.y += 1
                if self.intersects():
                    self.figure.y -= 1
                    self.freeze()

            def rotate(self):
                old_rotation = self.figure.rotation
                self.figure.rotate()
                if self.intersects():
                    self.figure.rotation = old_rotation

        pygame.init()

        frame_count = 0
        frame_rate = 60
        start_time = 90
        FALL_SPEED_LIMIT = 100

        BLACK = (0, 0, 0)
        WHITE = (255, 255, 255)
        GRAY = (171, 162, 157)

        size = (1280, 720)
        screen = pygame.display.set_mode(size)
        pygame.display.set_caption("Tetris")
        font = pygame.font.Font(r'assets/fonts/font2.ttf', 45)

        objects = []
        class ButtonGame():

            def __init__(self, x, y, width, height, buttonText='Button', onclickFunction=None, onePress=False):
                self.x = x
                self.y = y
                self.width = width
                self.height = height
                self.onclickFunction = onclickFunction
                self.onePress = onePress
                self.alreadyPressed = False

                self.fillColors = {
                    'normal': (209, 174, 255),
                    'hover': GRAY,
                    'pressed': '#333333',
                }
                self.buttonSurface = pygame.Surface((self.width, self.height))
                self.buttonRect = pygame.Rect(self.x, self.y, self.width, self.height)

                self.buttonSurf = font.render(buttonText, True, (20, 20, 20))
                objects.append(self)

            def process(self):
                mousePos = pygame.mouse.get_pos()
                self.buttonSurface.fill(self.fillColors['normal'])
                if self.buttonRect.collidepoint(mousePos):
                    self.buttonSurface.fill(self.fillColors['hover'])
                    if pygame.mouse.get_pressed(num_buttons=3)[0]:
                        self.buttonSurface.fill(self.fillColors['pressed'])
                        if self.onePress:
                            self.onclickFunction()
                        elif not self.alreadyPressed:
                            self.onclickFunction()
                            self.alreadyPressed = True
                    else:
                        self.alreadyPressed = False
                self.buttonSurface.blit(self.buttonSurf, [
                        self.buttonRect.width/2 - self.buttonSurf.get_rect().width/2,
                        self.buttonRect.height/2 - self.buttonSurf.get_rect().height/2
                    ])
                screen.blit(self.buttonSurface, self.buttonRect)

        def bac():
            mixer.music.stop()
            main_menu()
        
        def quit_game():
            pygame.quit()
            sys.exit()

        def gameover_time():
            paused = True
            while paused:
                mixer.music.pause()
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    if event.type == pygame.KEYDOWN:   
                        if event.key == pygame.K_m:
                            mixer.music.pause()   
                        if event.key == pygame.K_n:
                            mixer.music.unpause()

                font = pygame.font.Font(r'assets/fonts/heading.ttf', 85)
                text = font.render("TETRIS", True, (184, 28, 51))
                screen.blit(text, [100, 50])

                font = pygame.font.Font(r'assets/fonts/font2.ttf', 85)
                text_game_over = font.render("Game Over!!", True, (255, 0, 0))
                screen.blit(text_game_over, [80, 180])

                font = pygame.font.Font(r'assets/fonts/font2.ttf', 65)
                output_string = "Time : {0:02} m {1:02} sec".format(minutes, seconds)
                text = font.render(output_string, True, BLACK)
                screen.blit(text, [80, 340])
                for object in objects:
                    object.process()
                pygame.display.update()
            clock.tick(5)

        def pause_game():
            paused = True
            while paused:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_p:
                            paused = False
                        if event.key == pygame.K_m:
                            if mixer.music.get_busy():
                                mixer.music.pause()
                            else: 
                                 mixer.music.unpause()
                screen.fill((245, 222, 179))
                font = pygame.font.Font(r'assets/fonts/heading.ttf', 85)
                text = font.render("TETRIS", True, (184, 28, 51))
                screen.blit(text, [100, 50])

                font = pygame.font.Font(r'assets/fonts/font2.ttf', 75)
                text = font.render("GAME PAUSED", True, (0, 45, 125))
                screen.blit(text, [150, 200])
                text = font.render("Press 'p' to Play", True, (51, 0, 0))
                screen.blit(text, [150, 300])
                pygame.display.update()
            clock.tick(5)

        ButtonGame(60, 550, 160, 70, 'Restart', strt)
        ButtonGame(240, 550, 160, 70, 'Back', bac)
        ButtonGame(420, 550, 160, 70, 'Quit', quit_game)

        done = False
        clock = pygame.time.Clock()
        fps = 25
        game = Tetris(30, 22)
        counter = 0
        frame_count = 0

        fall_counter = 0
        level = 1
        fall_speed = 1.0

        pressing_down = False
        
        pygame.event.clear()
        while pygame.mouse.get_pressed()[0]:
            pygame.event.pump()
        
        while not done:

            if game.figure is None:
                game.new_figure()
            counter += 1
            if counter > 100000:
                counter = 0

            if game.linecount >= 5 * level:
                level += 1
                fall_speed += 2.0

            if counter % (fps // game.level // 2) == 0 or pressing_down:
                if game.state == "start":
                    game.go_down()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    done = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        game.rotate()
                    if event.key == pygame.K_DOWN:
                        pressing_down = True
                    if event.key == pygame.K_LEFT:
                        game.go_side(-1)
                    if event.key == pygame.K_RIGHT:
                        game.go_side(1)
                    if event.key == pygame.K_p:
                        pause_game()
                    if event.key == pygame.K_m:
                        if mixer.music.get_busy():
                            mixer.music.pause()
                        else: 
                             mixer.music.unpause()

                if event.type == pygame.KEYUP:
                        if event.key == pygame.K_DOWN:
                            pressing_down = False

            screen.fill((182, 233, 228))

            for object in objects:
                object.process()

            total_seconds = frame_count // frame_rate
            minutes = total_seconds // 60
            seconds = total_seconds % 60

            font = pygame.font.Font(r'assets/fonts/heading.ttf', 85)
            text = font.render("TETRIS", True, (184, 28, 51))
            screen.blit(text, [100, 50])

            font = pygame.font.Font(r'assets/fonts/font2.ttf', 65)
            output_string = "Time : {0:02}:{1:02} min".format(minutes, seconds)
            text = font.render(output_string, True, BLACK)
            screen.blit(text, [80, 200])

            text = font.render("Level : " + str(level), True, BLACK)
            screen.blit(text, [80, 260])

            text = font.render("Press 'p' to pause game", True, BLACK)
            screen.blit(text, [80, 380])

            text = font.render("Press 'm' to control music", True, BLACK)
            screen.blit(text, [80, 440])

            text = font.render("Score : " + str(game.score), True, BLACK)
            screen.blit(text, [80, 320])

            for i in range(game.height):
                for j in range(game.width):
                    pygame.draw.rect(screen, GRAY, [game.x + game.zoom * j, game.y + game.zoom * i, game.zoom, game.zoom], 1)
                    if game.field[i][j] > 0:
                        pygame.draw.rect(screen, colors[game.field[i][j]],
                                         [game.x + game.zoom * j + 1, game.y + game.zoom * i + 1, game.zoom - 2, game.zoom - 1])

            if game.figure is not None:
                for i in range(4):
                    for j in range(4):
                        p = i * 4 + j
                        if p in game.figure.image():
                            pygame.draw.rect(screen, colors[game.figure.color],
                                             [game.x + game.zoom * (j + game.figure.x) + 1,
                                              game.y + game.zoom * (i + game.figure.y) + 1,
                                              game.zoom - 2, game.zoom - 2])

            frame_count += 1
            clock.tick(frame_rate)

            text_gameover_score = font.render("Score : " + str(game.score), True, BLACK)
            text_gameover_level = font.render("Level : " + str(level), True, BLACK)
            if game.state == "gameover":
                screen.fill((255, 234, 174))
                screen.blit(text_gameover_score, [80, 270])
                screen.blit(text_gameover_level, [80, 410])
                gameover_time()

            fall_counter += fall_speed
            if fall_counter >= FALL_SPEED_LIMIT:
                fall_counter = 0
                game.go_down()

            pygame.display.flip()
    strt()
    pygame.quit()
    
def help_func():
    while True:
        HELP_MOUSE_POS = pygame.mouse.get_pos()

        SCREEN.fill((255, 255, 255))

        BG = pygame.image.load(r"assets/images/help_bg.png")
        BG = pygame.transform.scale(BG, (1280, 720))
        SCREEN.blit(BG, (0, 0))

        HELP_BACK = Button(image=pygame.image.load(r"assets/images/rect_bg.png"), pos=(1000, 660), 
                            text_input="Back", font=get_font(75), base_color="White", hovering_color="Black")

        HELP_BACK.changeColor(HELP_MOUSE_POS)
        HELP_BACK.update(SCREEN)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if HELP_BACK.checkForInput(HELP_MOUSE_POS):
                    main_menu()

        pygame.display.update()

def main_menu():
    while True:
        SCREEN.blit(BG, (0, 0))

        MENU_MOUSE_POS = pygame.mouse.get_pos()

        PLAY_BUTTON = Button(image=pygame.image.load(r"assets/images/purple_bg.png"), pos=(640, 570), 
                            text_input="Play", font=get_font(75), base_color="White", hovering_color="Green")
        HELP_BUTTON = Button(image=pygame.image.load(r"assets/images/purple_bg.png"), pos=(200, 570), 
                            text_input="Help", font=get_font(75), base_color="White", hovering_color="Gray")
        QUIT_BUTTON = Button(image=pygame.image.load(r"assets/images/purple_bg.png"), pos=(1080, 570), 
                            text_input="Quit", font=get_font(75), base_color="White", hovering_color="Red")

        for button in [PLAY_BUTTON, HELP_BUTTON, QUIT_BUTTON]:
            button.changeColor(MENU_MOUSE_POS)
            button.update(SCREEN)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if PLAY_BUTTON.checkForInput(MENU_MOUSE_POS):
                    play()
                if HELP_BUTTON.checkForInput(MENU_MOUSE_POS):
                    help_func()
                if QUIT_BUTTON.checkForInput(MENU_MOUSE_POS):
                    pygame.quit()
                    sys.exit()

        pygame.display.update()

main_menu()
