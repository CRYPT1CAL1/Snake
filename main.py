import pygame as pg
from pygame import Vector2 as vec
from random import randint
from sys import exit


pg.init()
cell_size = 35
cell_num = 25
game_display = pg.display.set_mode((cell_num * cell_size, cell_num * cell_size))
clock = pg.time.Clock()
apple = pg.image.load("graphics/apple.png").convert_alpha()
font = pg.font.Font("graphics/Poetsenone.ttf", 25)

UPDATE_GAME = pg.USEREVENT
pg.time.set_timer(UPDATE_GAME, 150)


class SNAKE:
    def __init__(self):
        self.body = [vec(7, 10), vec(6, 10), vec(5, 10)]
        self.direction = (0, 0)
        self.new_block = False

        self.btl = pg.image.load("graphics/body_top_left.png").convert_alpha()
        self.bbl = pg.image.load("graphics/body_bottom_left.png").convert_alpha()
        self.bbr = pg.image.load("graphics/body_bottom_right.png").convert_alpha()
        self.btr = pg.image.load("graphics/body_top_right.png").convert_alpha()

        self.bv = pg.image.load("graphics/body_vertical.png").convert_alpha()
        self.bh = pg.image.load("graphics/body_horizontal.png").convert_alpha()

        self.hu = pg.image.load("graphics/head_up.png").convert_alpha()
        self.hd = pg.image.load("graphics/head_down.png").convert_alpha()
        self.hl = pg.image.load("graphics/head_left.png").convert_alpha()
        self.hr = pg.image.load("graphics/head_right.png").convert_alpha()

        self.tu = pg.image.load("graphics/tail_up.png").convert_alpha()
        self.td = pg.image.load("graphics/tail_down.png").convert_alpha()
        self.tl = pg.image.load("graphics/tail_left.png").convert_alpha()
        self.tr = pg.image.load("graphics/tail_right.png").convert_alpha()

    def draw(self):
        self.update_head()
        self.update_tail()
        for index, block in enumerate(self.body):
            block_x = int(block.x * cell_size)
            block_y = int(block.y * cell_size)
            block_rect = pg.Rect(block_x, block_y, cell_size, cell_size)
            if index == 0:
                game_display.blit(self.head, block_rect)
            elif index == len(self.body) - 1:
                game_display.blit(self.tail, block_rect)
            else:
                prev_block = self.body[index + 1] - block
                next_block = self.body[index - 1] - block
                if prev_block.x == next_block.x:
                    game_display.blit(self.bv, block_rect)
                if prev_block.y == next_block.y:
                    game_display.blit(self.bh, block_rect)
                if prev_block == vec(0, 1) and next_block == vec(1, 0) or prev_block == vec(1, 0) and next_block == vec(0, 1):
                    game_display.blit(self.btl, block_rect)
                if prev_block == vec(-1, 0) and next_block == vec(0, 1) or prev_block == vec(0, 1) and next_block == vec(-1, 0):
                    game_display.blit(self.btr, block_rect)
                if prev_block == vec(0, -1) and next_block == vec(1, 0) or prev_block == vec(1, 0) and next_block == vec(0, -1):
                    game_display.blit(self.bbl, block_rect)
                if prev_block == vec(-1, 0) and next_block == vec(0, -1) or prev_block == vec(0, -1) and next_block == vec(-1, 0):
                    game_display.blit(self.bbr, block_rect)
    
    def update_head(self):
        # Subtracts the vector of the block after the head from the head to check head direction
        
        head_relative = self.body[0] - self.body[1]
        if head_relative == vec(1, 0):
            self.head = self.hr
        if head_relative == vec(-1, 0):
            self.head = self.hl
        if head_relative == vec(0, 1):
            self.head = self.hd
        if head_relative == vec(0, -1):
            self.head = self.hu

    def update_tail(self):
        # Subtracts the vector of the block before the tail from the tail to check tail direction
        
        tail_relative = self.body[-1] - self.body[-2]
        if tail_relative == vec(1, 0):
            self.tail = self.tr
        if tail_relative == vec(-1, 0):
            self.tail = self.tl
        if tail_relative == vec(0, 1):
            self.tail = self.td
        if tail_relative == vec(0, -1):
            self.tail = self.tu

    def move(self):
        if self.new_block:
            body_copy = self.body
            body_copy.insert(0, body_copy[0] + self.direction)
            self.body = body_copy
            self.new_block = False
        else:
            body_copy = self.body[:-1]
            body_copy.insert(0, body_copy[0] + self.direction)
            self.body = body_copy
    
    def reset(self):
        self.body = [vec(7, 10), vec(6, 10), vec(5, 10)]
        self.direction = (0, 0)

    def add_block(self):
        self.new_block = True


class FRUIT:
    def __init__(self):
        self.randomize()
        
    def draw(self):
        fruit_x, fruit_y = int(self.pos.x * cell_size), int(self.pos.y * cell_size)
        fruit_rect = pg.Rect(fruit_x, fruit_y, cell_size, cell_size)
        game_display.blit(apple, fruit_rect)

    def randomize(self):
        self.x = randint(0, cell_num - 1)
        self.y = randint(0, cell_num - 1)
        self.pos = vec(self.x, self.y)


class MAIN:
    def __init__(self):
        self.snake = SNAKE()
        self.fruit = FRUIT()
    
    def game_update(self):
        self.snake.move()
        self.check_collision()
        self.check_fail()
    
    def check_collision(self):
        if self.fruit.pos == self.snake.body[0]:
            self.fruit.randomize()
            self.snake.add_block()
        
        for block in self.snake.body[1:]:
            if block == self.fruit.pos:
                self.fruit.randomize()

    def check_fail(self):
        #1. Checks if outside game area
        #2. Checks if snake hits itself

        if not 0 <= self.snake.body[0].x < cell_num or not 0 <= self.snake.body[0].y < cell_num:
            self.snake.reset()
        
        for block in self.snake.body[1:]:
            if block == self.snake.body[0]:
                self.snake.reset()

    def draw_elements(self):
        self.draw_background()
        self.fruit.draw()
        self.snake.draw()
        self.draw_score()
    
    def draw_background(self):
        bg_colour = (190, 40, 25)
        for row in range(cell_num):
            if row % 2 == 0:
                for col in range(cell_num):
                    if col % 2 == 0:
                        bg_rect = pg.Rect(int(col * cell_size), int(row * cell_size), cell_size, cell_size)
                        pg.draw.rect(game_display, bg_colour, bg_rect)
            else:
                for col in range(cell_num):
                    if col % 2 != 0:
                        bg_rect = pg.Rect(int(col * cell_size), int(row * cell_size), cell_size, cell_size)
                        pg.draw.rect(game_display, bg_colour, bg_rect)

    def draw_score(self):
        score_x = (cell_num * cell_size) - 60
        score_y = (cell_num * cell_size) - 45
        score_text = str(len(self.snake.body) - 3)
        score_surface = font.render(score_text, True, (75, 12, 10))
        score_rect = score_surface.get_rect(center=(score_x, score_y))
        fruit_rect = apple.get_rect(midright=(score_rect.left, score_rect.centery))
        bg_rect = pg.Rect(fruit_rect.left - 10, fruit_rect.top - 5, fruit_rect.width + score_rect.width + 20, fruit_rect.height + 10)

        game_display.blit(score_surface, score_rect)
        game_display.blit(apple, fruit_rect)
        pg.draw.rect(game_display, (75, 12, 10), bg_rect, 2)

    def input_handler(self):
        if event.key == pg.K_DOWN and self.snake.direction != vec(0, -1):
            self.snake.direction = vec(0, 1)
        if event.key == pg.K_UP and self.snake.direction != vec(0, 1):
            self.snake.direction = vec(0, -1)
        if event.key == pg.K_LEFT and self.snake.direction != vec(1, 0):
            self.snake.direction = vec(-1, 0)
        if event.key == pg.K_RIGHT and self.snake.direction != vec(-1, 0):
            self.snake.direction = vec(1, 0)

game = MAIN()

while True:
    game_display.fill((120, 40, 15))
    game.draw_elements()
    pg.display.update()
    clock.tick(60)

    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            exit()
        if event.type == UPDATE_GAME:
            game.game_update()
        if event.type == pg.KEYDOWN:
            game.input_handler()