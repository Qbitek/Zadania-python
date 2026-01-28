import pygame
import random
import time

SCREEN_SIZE = 600
GRID = 30
COLS = SCREEN_SIZE // GRID
ROWS = SCREEN_SIZE // GRID
FPS = 8

BACKGROUND = (240, 240, 200)
SNAKE_COLOR = (40, 180, 60)
POISON_COLOR = (150, 50, 200)
FOOD_COLOR = (220, 60, 60)
TEXT_COLOR = (30, 30, 30)

UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

class Snake:
    def __init__(self):
        self.body = [(COLS // 3, ROWS // 2)]
        self.direction = RIGHT
        self.next_direction = RIGHT
        self.score = 0
        self.grow = 0
        
    def head(self):
        return self.body[0]
    
    def change_direction(self, new):
        if (new[0] + self.direction[0] != 0 or 
            new[1] + self.direction[1] != 0):
            self.next_direction = new
    
    def move(self):
        self.direction = self.next_direction
        x, y = self.head()
        dx, dy = self.direction
        
        new_x = (x + dx) % COLS
        new_y = (y + dy) % ROWS
        new_head = (new_x, new_y)
        
        if new_head in self.body[1:]:
            return False
        
        self.body.insert(0, new_head)
        
        if self.grow > 0:
            self.grow -= 1
        else:
            self.body.pop()
            
        return True
    
    def draw(self, screen):
        for p in self.body:
            r = pygame.Rect(p[0] * GRID, p[1] * GRID, GRID, GRID)
            pygame.draw.rect(screen, SNAKE_COLOR, r)
            pygame.draw.rect(screen, (0, 0, 0), r, 1)

class Fruit:
    def __init__(self):
        rand = random.random()
        if rand < 0.7:
            self.type = "good"
            self.color = FOOD_COLOR
            self.points = 1
            self.life = 8
        elif rand < 0.9:
            self.type = "poison"
            self.color = POISON_COLOR
            self.points = -2
            self.life = 6
        else:
            self.type = "gold"
            self.color = (255, 200, 0)
            self.points = 3
            self.life = 4
            
        self.position = (random.randint(0, COLS - 1), random.randint(0, ROWS - 1))
        self.spawn_time = time.time()
    
    def is_expired(self):
        return time.time() - self.spawn_time > self.life
    
    def draw(self, screen):
        x, y = self.position
        center_x = x * GRID + GRID // 2
        center_y = y * GRID + GRID // 2
        pygame.draw.circle(screen, self.color, (center_x, center_y), GRID // 2 - 2)

def run_game():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_SIZE, SCREEN_SIZE))
    pygame.display.set_caption("Snake Game")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 36)
    
    snake = Snake()
    fruit = None
    game_over = False
    game_won = False
    start_time = time.time()
    game_duration = 120
    current_speed = FPS
    last_speed_increase = start_time
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and not game_over and not game_won:
                if event.key == pygame.K_UP:
                    snake.change_direction(UP)
                elif event.key == pygame.K_DOWN:
                    snake.change_direction(DOWN)
                elif event.key == pygame.K_LEFT:
                    snake.change_direction(LEFT)
                elif event.key == pygame.K_RIGHT:
                    snake.change_direction(RIGHT)
        
        if not game_over and not game_won:
            if not snake.move():
                game_over = True
            
            current_time = time.time()
            if current_time - start_time >= game_duration:
                game_won = True
            
            if current_time - last_speed_increase >= 15:
                current_speed += 1
                last_speed_increase = current_time
            
            if fruit is None:
                fruit = Fruit()
                while fruit.position in snake.body:
                    fruit.position = (random.randint(0, COLS - 1), random.randint(0, ROWS - 1))
            elif fruit.is_expired():
                fruit = None
            
            if fruit and snake.head() == fruit.position:
                snake.score += fruit.points
                
                if fruit.type == "good":
                    snake.grow += 2
                elif fruit.type == "poison":
                    snake.grow -= 1
                    if len(snake.body) + snake.grow < 1:
                        game_over = True
                elif fruit.type == "gold":
                    snake.grow += 4
                
                fruit = None
        
        screen.fill(BACKGROUND)
        
        for x in range(0, SCREEN_SIZE, GRID):
            pygame.draw.line(screen, (200, 200, 180), (x, 0), (x, SCREEN_SIZE))
        for y in range(0, SCREEN_SIZE, GRID):
            pygame.draw.line(screen, (200, 200, 180), (0, y), (SCREEN_SIZE, y))
        
        if fruit:
            fruit.draw(screen)
        
        snake.draw(screen)
        
        elapsed = time.time() - start_time
        remaining = max(0, int(game_duration - elapsed))
        
        text = font.render(f"Score: {snake.score} | Time: {remaining}s | Speed: {current_speed}", True, TEXT_COLOR)
        screen.blit(text, (10, 10))
        
        if game_over:
            text = font.render("GAME OVER! Final score: " + str(snake.score), True, (255, 0, 0))
            screen.blit(text, (SCREEN_SIZE // 2 - text.get_width() // 2, SCREEN_SIZE // 2))
        elif game_won:
            text = font.render("TIME'S UP! Final score: " + str(snake.score), True, (0, 150, 0))
            screen.blit(text, (SCREEN_SIZE // 2 - text.get_width() // 2, SCREEN_SIZE // 2))
        
        pygame.display.update()
        clock.tick(current_speed)
    
    pygame.quit()

if __name__ == "__main__":
    run_game()