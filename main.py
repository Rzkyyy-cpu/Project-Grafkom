# main.py — Tahap 2: gerak + pantulan dinding

import glfw
from OpenGL.GL import *
import math, sys, time
from settings import *

# ── state bola ───────────────────────────────────────────────────────────


class Ball:
    def __init__(self, x, y, color, index=0, is_stripe=False):
        self.x = x
        self.y = y
        self.vx = 0.0  # kecepatan arah X (pixel/detik)
        self.vy = 0.0  # kecepatan arah Y
        self.color = color
        self.index = index
        self.stripe = is_stripe
        self.active = True  # False = sudah masuk lubang

    def update(self, dt):
        if not self.active:
            return

        # Gerakkan bola
        self.x += self.vx * dt
        self.y += self.vy * dt

        # Gesekan — bola melambat perlahan
        friction = 0.985
        self.vx *= friction
        self.vy *= friction

        # Hentikan bola kalau sudah sangat lambat
        speed = math.hypot(self.vx, self.vy)
        if speed < 2.0:
            self.vx = 0.0
            self.vy = 0.0

        # Pantulan dari dinding meja
        if self.x - BALL_RADIUS < PLAY_LEFT:
            self.x = PLAY_LEFT + BALL_RADIUS
            self.vx = abs(self.vx) * 0.85  # sedikit energi hilang
        if self.x + BALL_RADIUS > PLAY_RIGHT:
            self.x = PLAY_RIGHT - BALL_RADIUS
            self.vx = -abs(self.vx) * 0.85
        if self.y - BALL_RADIUS < PLAY_TOP:
            self.y = PLAY_TOP + BALL_RADIUS
            self.vy = abs(self.vy) * 0.85
        if self.y + BALL_RADIUS > PLAY_BOTTOM:
            self.y = PLAY_BOTTOM - BALL_RADIUS
            self.vy = -abs(self.vy) * 0.85

    def is_moving(self):
        return abs(self.vx) > 0.5 or abs(self.vy) > 0.5


# ── inisialisasi semua bola ───────────────────────────────────────────────


def make_balls():
    balls = []

    # 15 bola dalam formasi segitiga
    d = BALL_RADIUS * 2.05
    dx = d * math.cos(math.radians(30))
    idx = 0
    for row in range(5):
        count = row + 1
        for col in range(count):
            x = RACK_START_X + row * dx
            y = RACK_START_Y + (col - (count - 1) / 2.0) * d
            balls.append(
                Ball(x, y, BALL_COLORS[idx], index=idx + 1, is_stripe=(idx >= 8))
            )
            idx += 1

    # Bola cue (putih) — index 0
    cue = Ball(CUE_START_X, CUE_START_Y, COLOR_CUE_BALL, index=0)
    return cue, balls


# ── helpers gambar ────────────────────────────────────────────────────────


def draw_rect(x, y, w, h, color):
    glColor3f(*color)
    glBegin(GL_QUADS)
    glVertex2f(x, y)
    glVertex2f(x + w, y)
    glVertex2f(x + w, y + h)
    glVertex2f(x, y + h)
    glEnd()


def draw_circle(cx, cy, r, color, segments=64):
    glColor3f(*color)
    glBegin(GL_TRIANGLE_FAN)
    glVertex2f(cx, cy)
    for i in range(segments + 1):
        a = 2 * math.pi * i / segments
        glVertex2f(cx + r * math.cos(a), cy + r * math.sin(a))
    glEnd()


def draw_circle_outline(cx, cy, r, color, thickness=1.5, segments=64):
    glColor3f(*color)
    glLineWidth(thickness)
    glBegin(GL_LINE_LOOP)
    for i in range(segments):
        a = 2 * math.pi * i / segments
        glVertex2f(cx + r * math.cos(a), cy + r * math.sin(a))
    glEnd()


# ── meja ──────────────────────────────────────────────────────────────────


def draw_table():
    draw_rect(TABLE_X, TABLE_Y, TABLE_WIDTH, TABLE_HEIGHT, COLOR_TABLE_WOOD)
    draw_rect(
        TABLE_X + 10, TABLE_Y + 10, TABLE_WIDTH - 20, TABLE_HEIGHT - 20, COLOR_CUSHION
    )
    draw_rect(
        PLAY_LEFT,
        PLAY_TOP,
        PLAY_RIGHT - PLAY_LEFT,
        PLAY_BOTTOM - PLAY_TOP,
        COLOR_TABLE_FELT,
    )

    mx = TABLE_X + TABLE_WIDTH / 2
    holes = [
        (PLAY_LEFT, PLAY_TOP),
        (mx, TABLE_Y + 18),
        (PLAY_RIGHT, PLAY_TOP),
        (PLAY_LEFT, PLAY_BOTTOM),
        (mx, TABLE_Y + TABLE_HEIGHT - 18),
        (PLAY_RIGHT, PLAY_BOTTOM),
    ]
    for hx, hy in holes:
        draw_circle(hx, hy, 20, (0.0, 0.0, 0.0))
        draw_circle(hx, hy, 17, (0.08, 0.05, 0.02))

    glColor3f(0.5, 0.8, 0.5)
    glLineWidth(1)
    glBegin(GL_LINES)
    glVertex2f(CUE_START_X, PLAY_TOP)
    glVertex2f(CUE_START_X, PLAY_BOTTOM)
    glEnd()
    draw_circle_outline(CUE_START_X, CUE_START_Y, 30, (0.5, 0.8, 0.5), thickness=1)


# ── gambar satu bola ──────────────────────────────────────────────────────


def draw_ball(b):
    if not b.active:
        return
    x, y = b.x, b.y
    r = BALL_RADIUS

    draw_circle(x, y, r, b.color)

    if b.stripe:
        draw_circle(x, y, r, (1.0, 1.0, 1.0))
        draw_circle(x, y, r * 0.65, b.color)

    draw_circle(x, y, r * 0.35, (1.0, 1.0, 1.0))
    draw_circle_outline(x, y, r, (0.0, 0.0, 0.0), thickness=1)


# ── info di judul window ──────────────────────────────────────────────────


def update_title(window, cue, balls):
    moving = cue.is_moving() or any(b.is_moving() for b in balls)
    status = "Bergerak..." if moving else "Tekan SPACE untuk test gerak"
    glfw.set_window_title(window, f"Billiard 2D  |  {status}")


# ── setup 2D ─────────────────────────────────────────────────────────────


def setup_2d():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0, WINDOW_WIDTH, WINDOW_HEIGHT, 0, -1, 1)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()


# ── main ──────────────────────────────────────────────────────────────────


def main():
    if not glfw.init():
        sys.exit("GLFW gagal")

    glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 2)
    glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 1)

    window = glfw.create_window(WINDOW_WIDTH, WINDOW_HEIGHT, "Billiard 2D", None, None)
    if not window:
        glfw.terminate()
        sys.exit("Window gagal")

    glfw.make_context_current(window)
    setup_2d()

    cue, balls = make_balls()
    last_time = time.time()

    # ── keyboard callback ──────────────────────────────────────────────
    def on_key(win, key, scancode, action, mods):
        nonlocal cue, balls  # ← pindah ke baris pertama
        if action != glfw.PRESS:
            return

        if key == glfw.KEY_SPACE:
            import random

            cue.vx = random.uniform(300, 600)
            cue.vy = random.uniform(-150, 150)

        if key == glfw.KEY_R:
            cue, balls = make_balls()

    # ── loop utama ─────────────────────────────────────────────────────
    while not glfw.window_should_close(window):
        now = time.time()
        dt = min(now - last_time, 0.05)  # max 50ms agar tidak lompat
        last_time = now

        # Update posisi semua bola
        cue.update(dt)
        for b in balls:
            b.update(dt)

        # Render
        glClearColor(*COLOR_BG, 1.0)
        glClear(GL_COLOR_BUFFER_BIT)

        draw_table()
        for b in balls:
            draw_ball(b)
        draw_ball(cue)

        update_title(window, cue, balls)

        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()


main()
