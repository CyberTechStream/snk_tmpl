import pygame

pygame.init()
from random import randint


# ---------------- Базовий клас ----------------
class Sprite:
    def __init__(self, x, y, w, h, img):
        self.img = pygame.image.load(img)
        self.rect = pygame.Rect(x, y, w, h)

    def draw(self, surface):
        surface.blit(self.img, (self.rect.x, self.rect.y))


class Eat(Sprite):
    '''Клас для їжі'''

    def __init__(self, x, y, w, h, img, good=True):
        super().__init__(x, y, w, h, img)
        self.good = good
        self.timer = 0

    def update(self):
        self.timer += 1
        if self.timer > 100:
            self.timer = 0
            self.random_position()

    def random_position(self):
        self.timer = 0
        self.rect.x = randint(0, 400)
        self.rect.y = randint(0, 400)


class Head(Sprite):
    '''Клас для голови змійки'''

    def __init__(self, x, y, w, h, img):
        super().__init__(x, y, w, h, img)
        self.dx = 0
        self.dy = -2
        self.bum = pygame.image.load('bum.png')
        self.anim = 0

    def move(self):
        '''Рух голови'''
        self.rect.x += self.dx
        self.rect.y += self.dy

    def update(self):
        '''Оновлення напрямку руху голови'''
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.img = pygame.image.load('head_l.png')
            self.dx = -2
            self.dy = 0
        if keys[pygame.K_RIGHT]:
            self.img = pygame.image.load('head_r.png')
            self.dx = 2
            self.dy = 0
        if keys[pygame.K_UP]:
            self.img = pygame.image.load('head_u.png')
            self.dx = 0
            self.dy = -2
        if keys[pygame.K_DOWN]:
            self.img = pygame.image.load('head_d.png')
            self.dx = 0
            self.dy = 2

    def check_bounds(self):
        '''Перевірка виходу за межі екрану'''
        if self.rect.x < 0 or self.rect.x > 500 - self.rect.width or self.rect.y < 0 or self.rect.y > 500 - self.rect.height:
            self.rect.x = 100
            self.rect.y = 100
            return True
        return False

    def draw(self, surface):
        '''Малювання голови і анімації зіткнення'''
        super().draw(surface)
        if self.anim > 0:
            self.anim += 1
            surface.blit(self.bum, (self.rect.x, self.rect.y))
        if self.anim > 20:
            self.anim = 0


class Snake:
    '''Клас для змійки'''

    def __init__(self):
        # список сегментів хвоста
        self.tail = []
        self.head = Head(100, 100, 20, 20, 'head_u.png')  # початкова позиція голови
        # кількість з'їденої їжі
        # історія руху голови
        # відстань між сегментами (кадрів)
        pass

    def update(self):
        '''Оновлення стану змійки'''
        # рухаємо голову
        self.head.move()
        self.head.update()
        # перевіряємо зіткнення з межами та хвостом

        # якщо зіткнення було, запускаємо анімацію і скидаємо змійку

        # записуємо координати голови в історію

        # зберігаємо історію достатньо довгою для всіх сегментів

        # рухаємо хвіст
        pass

    def draw(self, surface):
        '''Малювання змійки'''
        # малюємо голову
        self.head.draw(surface)
        for segment in self.tail:
            segment.draw(surface)


    def move_tail(self):
        '''Рух хвоста'''
        for i, t in enumerate(self.tail):
            index = (i + 1) * self.spacing
            if index < len(self.history):
                t.rect.x, t.rect.y = self.history[index]

    def bounds_tail(self):
        '''Перевірка зіткнення голови з хвостом'''
        # перевіряємо зіткнення з кожним сегментом хвоста, окрім першого
        if len(self.tail) > 2:
            for i in range(1, len(self.tail)):
                if self.tail[i].rect.colliderect(self.head.rect):
                    return True
            return False

    def eat(self, food):
        '''Перевірка зіткнення з їжею і збільшення змійки'''

        '''Якщо голова зіткнулася з їжею'''
        '''Якщо їжа корисна, додаємо сегмент до хвоста і збільшуємо лічильник'''
        '''Якщо їжа шкідлива, запускаємо анімацію і скидаємо змійку'''
        pass


class Label(Sprite):
    def __init__(self, x, y, w, h, img, font_size=30):
        self.font = pygame.font.SysFont('Arial', font_size)
        self.color = (158, 42, 5)
        self.img  = pygame.image.load(img)
        self.text = ''
        super().__init__(x, y, w, h, img)

    def draw(self, surface, text):
        super().draw(surface)
        self.text = self.font.render(text, True, self.color)
        surface.blit(self.text, (self.rect.x + 40, self.rect.y + 30))

class Button(Sprite):
    def __init__(self, x, y, w, h, img):
        super().__init__(x, y, w, h, img)
        self.clicked = False

    def is_clicked(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.clicked = True
                return True
        return False

# ---------------- Ініціалізація ----------------
screen = pygame.display.set_mode((500, 500))
fon = pygame.image.load('fon.png')
clock = pygame.time.Clock()
running = True

snake = Snake()
good_Eat = Eat(randint(0, 400), randint(0, 400), 40, 40, 'good_eat.png')
bad_Eat = Eat(randint(0, 400), randint(0, 400), 40, 40, 'bed_Eat.png', False)

timer = Label(400, 10, 140, 50, 'timer.png', 40)
count = Label(0, 10, 140, 50, 'count.png', 40)

start_fon = pygame.image.load('start_fon.png')
start_button = Button(200, 200, 200, 100, 'btn.png')
font = pygame.font.SysFont('Arial', 50)
text = font.render('SNAKE', True, (158, 42, 5))
end_game = False
# ---------------- Основний цикл ----------------
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not end_game:
        screen.blit(fon, (0, 0))
        snake.update()
        snake.draw(screen)

        '''Малюємо їжу і перевіряємо зіткнення'''
        '''Перевіряємо час і оновлюємо таймер'''
        '''Якщо час вийшов, показуємо екран кінця гри'''
        '''Малюємо таймер і лічильник'''
        '''Якщо гра закінчена, показуємо екран кінця гри'''


    else:
        screen.blit(start_fon, (0, 0))
        screen.blit(end_text, (150, 200))

    pygame.display.flip()
    clock.tick(40)

pygame.quit()

