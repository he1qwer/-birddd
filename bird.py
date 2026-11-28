from pygame import *
from random import randint

# Ініціалізуємо Pygame та створюємо вікно 1200x800
init()
window_size = 1200, 800
window = display.set_mode(window_size)
clock = time.Clock()  # Лічильник кадрів (FPS)

# Прямокутник гравця: (x, y, ширина, висота)
player_rect = Rect(150, window_size[1] // 2 - 100, 100, 100)


def generate_pipes(count, pipe_width=140, gap=280, min_height=50, max_height=440, distance=650):
    pipes = []
    start_x = window_size[0]  # Перша пара труб з'являється за правим краєм екрана
    for i in range(count):
        height = randint(min_height, max_height)
        top_pipe = Rect(start_x, 0, pipe_width, height)

        # Нижня труба починається після проміжку (gap) і йде до низу екрана
        bottom_pipe = Rect(start_x, height + gap, pipe_width, window_size[1] - (height + gap))
        pipes.extend([top_pipe, bottom_pipe])
        start_x += distance
    return pipes 
  

pies = generate_pipes(150)
main_font = font.Font(None, 100)  # Шрифт для відображення рахунку
score = 0  # Лічильник рахунку
lose = False  # Стан програшу (True — гравець програв)
y_vel = 2  # Початкова швидкість падіння після програшу

# Головний ігровий цикл
while True:
    # Обробка подій (натискання кнопок вікна тощо)
    for e in event.get():
        if e.type == QUIT:
            quit()

    # Малюємо фон і гравця
    window.fill('sky blue')
    draw.rect(window, 'red', player_rect)

    # Перебираємо копію списку труб, щоб можна було безпечно видаляти елементи
    for pie in pies [:]:
        if not lose:
            pie.x -= 10
        draw.rect(window, 'green', pie)

        # Якщо труба вийшла за лівий край — видаляємо її та додаємо 0.5 бала (за пару = 1 бал)
        if pie.x <= 100:
            pies.remove(pie)
            score += 0.5

        # Перевіряємо зіткнення гравця з трубою
        if player_rect.colliderect(pie):
            lose = True

    # Якщо труб залишилося мало — генеруємо нову порцію
    if len(pies)<8:
        pies += generate_pipes(150)

    # Малюємо поточний рахунок зверху по центру екрана
    score_text = main_font.render(f'{int(score)}', 1, 'black')
    center_text = window_size[0] // 2 - score_text.get_rect().w // 2
    window.blit(score_text, (center_text, 40))

    display.update()  # Оновлюємо кадр на екрані
    clock.tick(60)  # Обмежуємо гру до 60 кадрів на секунду

    # Керування клавішами
    keys = key.get_pressed()
    if keys[K_w] and not lose:
        player_rect.y -= 15  # Рух вгору
    if keys[K_s] and not lose:
        player_rect.y += 15  # Рух вниз

    # Перезапуск гри клавішею R після програшу
    if keys[K_r] and lose:
        lose = False
        score = 0
        pies = generate_pipes(150)
        player_rect.y = window_size[1] // 2 - 100
        y_vel = 2

    # Програш при падінні на нижній край екрана
    if player_rect.y >= window_size[1] - player_rect.h:
        lose = True

    # Прискорене падіння гравця після програшу
    if lose:
        player_rect.y += y_vel
        y_vel *= 1.1