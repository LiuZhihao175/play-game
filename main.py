import pygame
import sys

pygame.init()

# 窗口大小
WIDTH = 1000
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("闯关")

clock = pygame.time.Clock()

# 颜色
WHITE = (255, 255, 255)
BLUE = (50, 120, 255)
GREEN = (0, 200, 100)
RED = (255, 80, 80)
YELLOW = (255, 220, 0)
BLACK = (30, 30, 30)

# 玩家
player = pygame.Rect(100, 400, 50, 50)

player_speed = 5
jump_power = -15
gravity = 0.8
y_velocity = 0

on_ground = False

# 平台
platforms = [
    pygame.Rect(0, 550, 1000, 50),
    pygame.Rect(200, 450, 200, 20),
    pygame.Rect(500, 350, 200, 20),
    pygame.Rect(780, 250, 150, 20)
]

# 金币
coins = [
    pygame.Rect(260, 410, 20, 20),
    pygame.Rect(560, 310, 20, 20),
    pygame.Rect(830, 210, 20, 20)
]

score = 0

# 终点
goal = pygame.Rect(900, 180, 50, 70)

font = pygame.font.Font(None, 40)

running = True

while running:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # 按键
    keys = pygame.key.get_pressed()

    if keys[pygame.K_a]:
        player.x -= player_speed

    if keys[pygame.K_d]:
        player.x += player_speed

    if keys[pygame.K_SPACE] and on_ground:
        y_velocity = jump_power
        on_ground = False

    # 重力
    y_velocity += gravity
    player.y += y_velocity

    # 碰撞检测
    on_ground = False

    for platform in platforms:

        if player.colliderect(platform):

            if y_velocity > 0:
                player.bottom = platform.top
                y_velocity = 0
                on_ground = True

    # 掉下地图
    if player.y > HEIGHT:
        player.x = 100
        player.y = 400
        y_velocity = 0

    # 吃金币
    for coin in coins[:]:

        if player.colliderect(coin):
            coins.remove(coin)
            score += 1

    # 到达终点
    if player.colliderect(goal):

        win_text = font.render("YOU WIN!", True, YELLOW)
        screen.blit(win_text, (400, 100))
        pygame.display.update()
        pygame.time.delay(3000)

        running = False

    # 背景
    screen.fill(BLACK)

    # 画平台
    for platform in platforms:
        pygame.draw.rect(screen, GREEN, platform)

    # 画金币
    for coin in coins:
        pygame.draw.ellipse(screen, YELLOW, coin)

    # 画终点
    pygame.draw.rect(screen, RED, goal)

    # 画玩家
    pygame.draw.rect(screen, BLUE, player)

    # 分数
    score_text = font.render(f"Coins: {score}", True, WHITE)
    screen.blit(score_text, (20, 20))

    pygame.display.update()

pygame.quit()
sys.exit()