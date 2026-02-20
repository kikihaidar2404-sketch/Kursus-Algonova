from random import randint
from pygame import *

window = display.set_mode((700, 500))
display.set_caption('Permainan Shooter Favoritku!')
background = transform.scale(image.load('galaxy.jpg'), (700, 500))
window.blit(background, (0, 0))
font.init()
font = font.Font(None, 36)
mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
missed_enemies = 0
bullets = sprite.Group()
enemies = sprite.Group()

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, image_width=65, image_height=65):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (image_width, image_height))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Bullet(GameSprite):
    def __init__(self, player_image, player_x, player_y, player_speed, image_width=5, image_height=15):
        super().__init__(player_image, player_x, player_y, player_speed, image_width, image_height)
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()

class Player(GameSprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        self.score = 0
        super().__init__(player_image, player_x, player_y, player_speed)
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < 635:
            self.rect.x += self.speed
        if keys[K_SPACE]:
            self.fire()
    def fire(self):
        bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, 10)
        bullets.add(bullet)
        mixer.Sound('fire.ogg').play()

class Enemy(GameSprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__(player_image, player_x, player_y, player_speed)
    def update(self):
        self.rect.y += self.speed
        if self.rect.y > 500:
            self.rect.y = 0
            self.rect.x = randint(40, 660)
            global missed_enemies
            missed_enemies += 1

player = Player('rocket.png', 320, 430, 15)
def gererate_enemies(number=5):
    for i in range(number):
        enemy = Enemy('ufo.png', randint(40, 660), 0, randint(1, 4))
        enemies.add(enemy)
gererate_enemies(5)
finish = False
run = True
while run:
    for e in event.get():
        if e.type == QUIT:
            run = False
        if e.type == KEYDOWN:
            if e.key == K_ESCAPE:
                run = False
            if e.key == K_r:
                finish = False
                missed_enemies = 0
                player.score = 0
                bullets.empty()
                enemies.empty()
                gererate_enemies(5)
                mixer.music.play()
    if not finish:
        window.blit(background,(0,0))
        score_text = font.render(f'Score: {player.score}', True, (255, 255, 255))
        window.blit(score_text, (10, 10))
        missed_enemies_text = font.render(f'Missed Enemies: {missed_enemies}', True, (255, 255, 255))
        window.blit(missed_enemies_text, (10, 50))
        player.update()
        bullets.update()
        player.reset()
        enemies.draw(window)
        enemies.update()
        bullets.draw(window)
        if missed_enemies >= 3 or sprite.spritecollide(player, enemies, False):
            finish = True
            lose_text = font.render('You Lose!', True, (255, 0, 0))
            window.blit(lose_text, (300, 200))
            lose_text = font.render('Pencet R untuk mengulang', True, (0, 255, 0))
            # lose_background = transform.scale(image.load('lose.jpg'), (700, 500))
            # window.blit(lose_background, (0, 0))
            window.blit(lose_text, (200, 450))
            mixer.music.stop()
        is_fired = sprite.groupcollide(bullets, enemies, True, True)
        for bullet in is_fired:
            player.score += 1
            enemy = Enemy('ufo.png', randint(40, 660), 0, randint(1, 4))
            enemies.add(enemy) 
        if player.score >= 10:
            finish = True
            lose_text = font.render('You Win!', True, (0, 255, 0))
            window.blit(lose_text, (300, 200))
            lose_text = font.render('Pencet R untuk mengulang', True, (0, 255, 0))
            # winner_background = transform.scale(image.load('win.jpg'), (700, 500))
            # window.blit(winner_background, (0, 0))
            window.blit(lose_text, (200, 450))
            mixer.music.stop()
        display.update()
    time.delay(50)