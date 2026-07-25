import pygame, random

AGENT_INIT_COUNT = 200
AGENT_MAX_COUNT = 800
MUTATION_RANGE = 10

pygame.init()

screen = pygame.display.set_mode((1300, 650))

pygame.display.set_caption('Simple Evolution')

clock = pygame.time.Clock()

pygame.mouse.set_visible(False)

class Agent:
    def __init__(self, x, y, vx, vy, col = None):
        self.x, self.y = x, y
        self.vx, self.vy = vx + random.uniform(-MUTATION_RANGE, MUTATION_RANGE), vy + random.uniform(-MUTATION_RANGE, MUTATION_RANGE)
        self.col = col if col else (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        self.innerTime = 0 + random.random()
        
    def render(self):
        pygame.draw.aacircle(screen, self.col, (self.x, self.y), 3)
        
    def update(self, windx, windy, dt):
        self.x += (self.vx + windx) * dt
        self.y += (self.vy + windy) * dt
        self.innerTime += dt
        
        return (self.x > 0) and (self.x < 1300) and (self.y > 0) and (self.y < 650)
        
    def procreate(self):
        if self.innerTime <= 1:
            return False,
        return (True, Agent(self.x, self.y, self.vx, self.vy, self.col), Agent(self.x, self.y, self.vx, self.vy, self.col))

agents = []

for _ in range(AGENT_INIT_COUNT):
    agents.append(Agent(random.randint(0, 1300), random.randint(0, 650), 0, 0))

running = True

while running:
    
    dt = clock.tick(30)/1000
    
    mx, my = pygame.mouse.get_pos()
    
    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            
            running = False
            
    screen.fill((0,0,0))
    
    pygame.draw.aaline(screen, (128,128,128), (650, 325), (mx, my), 3)
    
    for a in agents[:]:
        canlive = a.update((mx-650)/2, (my-325)/2, dt)
        a.render()
        
        if not canlive:
            agents.remove(a)
            continue
        
        if len(agents) <= AGENT_MAX_COUNT:
            result = a.procreate()
            if result[0] is False:
                continue
            agents.append(result[1])
            agents.append(result[2])
            agents.remove(a)
    
    pygame.display.flip()
            
pygame.quit()