from pygame import *
import pygame
import random

print("Hello")

clock = time.Clock()
win_width = 700
win_height = 500
window = pygame.display.set_mode((win_width, win_height))
pygame.display.set_caption("Пригоди Робота")


img_back = "background.jpg"
img_hero = "robot.png"
img_battery = "battery.png"
img_trap = "laser.png"


try:
    background = transform.scale(image.load(img_back), (win_width, win_height))
except:
    background = Surface((win_width, win_height))
    background.fill((30, 30, 40))


run = True
finish = False

score = 0
traps_caught = 0


class GameSprite(sprite.Sprite):

    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__()

        try:
            self.image = transform.scale(
                image.load(player_image),
                (size_x, size_y)
            )
        except:

            self.image = Surface((size_x, size_y))

            if "robot" in player_image:
                self.image.fill((0, 200, 255))
            elif "battery" in player_image:
                self.image.fill((0, 255, 0))
            else:
                self.image.fill((255, 0, 0))

        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):

    def update(self):
        keys = key.get_pressed()

        if (keys[K_LEFT] or keys[K_a]) and self.rect.x > 5:
            self.rect.x -= self.speed

        if (keys[K_RIGHT] or keys[K_d]) and self.rect.x < win_width - self.rect.width - 5:
            self.rect.x += self.speed


class Battery(GameSprite):

    def update(self):
        self.rect.y += self.speed

        if self.rect.y > win_height:
            self.rect.x = random.randint(50, win_width - 50)
            self.rect.y = random.randint(-100, -40)
            self.speed = random.randint(2, 5)


ship = Player(
    img_hero,
    win_width - 140,
    win_height - 110,
    100,
    80,
    10
)


# Батарейки
batteries = sprite.Group()

for i in range(4):
    battery = Battery(
        img_battery,
        random.randint(50, win_width - 50),
        random.randint(-200, 0),
        40,
        40,
        random.randint(2, 5)
    )

    batteries.add(battery)


# Пастки
traps = sprite.Group()

for i in range(2):
    trap = Battery(
        img_trap,
        random.randint(50, win_width - 50),
        random.randint(-300, 0),
        40,
        40,
        random.randint(2, 5)
    )

    traps.add(trap)


# Тексти
font.init()
font1 = font.SysFont("Arial", 40, bold=True)

win_text = font1.render(
    "Робот заряджений! Перемога!",
    True,
    (0, 255, 0)
)

lose_text = font1.render(
    "Робот розрядився! Поразка!",
    True,
    (255, 0, 0)
)


# Ігровий цикл
while run:

    for e in event.get():

        if e.type == QUIT:
            run = False

    if not finish:

        # Фон
        window.blit(background, (0, 0))

        # Гравець
        ship.update()
        ship.reset()

        # Батарейки
        batteries.update()
        batteries.draw(window)

        # Пастки
        traps.update()
        traps.draw(window)


        # Збір батарейок
        collected = sprite.spritecollide(
            ship,
            batteries,
            True
        )

        if collected:
            score += len(collected)
            battery = Battery(img_battery, random.randint(50, win_width - 50), random.randint(-200, 0), 40, 40, random.randint(2, 5))
            batteries.add(battery)


        # Зіткнення з пастками
        caught = sprite.spritecollide(
            ship,
            traps,
            True
        )

        if caught:
            traps_caught += len(caught)
            trap = Battery(img_trap, random.randint(50, win_width - 50), random.randint(-300, 0), 40, 40, random.randint(2, 5))
            traps.add(trap)


        # Перевірка перемоги
        if score >= 10:
            finish = True


        # Перевірка поразки
        if traps_caught >= 5:
            finish = True


        # Інформація на екрані
        score_text = font1.render(
            "Батарейки: " + str(score) + "/10",
            True,
            (255, 255, 255)
        )

        traps_text = font1.render(
            "Пастки: " + str(traps_caught) + "/5",
            True,
            (255, 255, 255)
        )

        window.blit(score_text, (20, 20))
        window.blit(traps_text, (20, 65))


    else:

        # Екран перемоги або поразки
        window.blit(background, (0, 0))

        if score >= 10:
            window.blit(
                win_text,
                (
                    150,
                    150
                )
            )

        else:
            window.blit(
                lose_text,
                (
                    150,
                    150
                )
            )


    display.update()
    clock.tick(60)