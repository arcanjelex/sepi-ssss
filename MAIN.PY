import random

WIDTH = 600
HEIGHT = 600
GRID_SIZE = 20

snake = [(300, 300)]
direction = (GRID_SIZE, 0)
food = (random.randrange(0,WIDTH, GRID_SIZE),
       random.randrange(0,HEIGHT, GRID_SIZE))
game_over:bool = False
score:int = 0

SPEED:float = 0.1 

def draw():
    screen.clear()
    screen.fill("black")
    for segment in snake:
     screen.draw.filled_rect(Rect(segment,(GRID_SIZE, GRID_SIZE)), "green")
     
    screen.draw.filled_rect(Rect(food,(GRID_SIZE, GRID_SIZE)), "red")
 
    screen.draw.text(f"Score: {score}", (10,10), color="white") 
 
    if game_over:
        screen.draw.text("""GAME OVER
        Press R to restart""",
        center=(WIDTH//2, HEIGHT//2),
        fontsize=50,
        color="white")
        
     
     
def move_snake():
  global food, game_over, score
  
  if game_over:
    return

  head_x, head_y = snake[0]
  dx, dy = direction
  new_head = (head_x + dx, head_y + dy)
 
  if(new_head[0] < 0 or new_head[0] >= WIDTH or
    new_head[1] < 0 or new_head[1] >= HEIGHT):
     game_over = True
     return
 
  if new_head in snake:
     game_over = True
     return
 
  snake.insert(0, new_head)
 
  if new_head == food:
     score += 1
     food =( random.randrange(0,WIDTH, GRID_SIZE),
       random.randrange(0,HEIGHT, GRID_SIZE))
  else:
    snake.pop()
    
def on_key_down(key):
    global direction, snake, game_over, score
    
    if key == keys.UP and direction != (0, GRID_SIZE):
        direction = (0, -GRID_SIZE)
    elif key == keys.DOWN and direction !=(0, -GRID_SIZE):
        direction = (0, -GRID_SIZE)
    elif key == keys.RIGHT and direction !=(-GRID_SIZE, 0):
        direction = (0, -GRID_SIZE)
    elif key == keys.LEFT and direction !=(-GRID_SIZE, 0):
        direction = (0, -GRID_SIZE)
    elif key == keys.R and game_over:
        snake[:] = [(300, 300)]
        direction = (GRID_SIZE, 0)
        score = 0
        game_over = False
        
clock.schedule_interval(move_snake, SPEED)