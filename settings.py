# settings.py

# Ukuran window
WINDOW_WIDTH = 1100
WINDOW_HEIGHT = 700

# Ukuran meja billiard (di dalam window)
TABLE_X = 80  # posisi kiri meja
TABLE_Y = 60  # posisi atas meja
TABLE_WIDTH = 940
TABLE_HEIGHT = 560

# Tebal bantalan (cushion) meja
CUSHION = 40

# Batas area bermain (bola tidak boleh lewat ini)
PLAY_LEFT = TABLE_X + CUSHION
PLAY_RIGHT = TABLE_X + TABLE_WIDTH - CUSHION
PLAY_TOP = TABLE_Y + CUSHION
PLAY_BOTTOM = TABLE_Y + TABLE_HEIGHT - CUSHION

# Ukuran bola
BALL_RADIUS = 14

# Warna (format R, G, B dalam 0.0 - 1.0)
COLOR_TABLE_FELT = (0.13, 0.50, 0.20)  # hijau meja
COLOR_TABLE_WOOD = (0.40, 0.22, 0.08)  # coklat kayu tepi
COLOR_CUSHION = (0.10, 0.40, 0.15)  # hijau gelap bantalan
COLOR_BG = (0.15, 0.10, 0.05)  # latar gelap
COLOR_CUE_BALL = (1.0, 1.0, 1.0)  # bola putih
COLOR_EIGHT_BALL = (0.05, 0.05, 0.05)  # bola 8 hitam

# Warna 15 bola bernomor (1-15)
BALL_COLORS = [
    (1.0, 0.85, 0.0),  # 1  kuning
    (0.1, 0.2, 0.8),  # 2  biru
    (0.8, 0.1, 0.1),  # 3  merah
    (0.5, 0.0, 0.5),  # 4  ungu
    (0.9, 0.4, 0.0),  # 5  oranye
    (0.1, 0.5, 0.1),  # 6  hijau
    (0.6, 0.0, 0.0),  # 7  merah tua
    (0.05, 0.05, 0.05),  # 8  hitam
    (1.0, 0.85, 0.0),  # 9  kuning stripe
    (0.1, 0.2, 0.8),  # 10 biru stripe
    (0.8, 0.1, 0.1),  # 11 merah stripe
    (0.5, 0.0, 0.5),  # 12 ungu stripe
    (0.9, 0.4, 0.0),  # 13 oranye stripe
    (0.1, 0.5, 0.1),  # 14 hijau stripe
    (0.6, 0.0, 0.0),  # 15 merah tua stripe
]

# Posisi awal bola dalam formasi segitiga
# Bola cue (putih) di kiri, 15 bola di kanan
CUE_START_X = TABLE_X + TABLE_WIDTH * 0.25
CUE_START_Y = TABLE_Y + TABLE_HEIGHT * 0.5

RACK_START_X = TABLE_X + TABLE_WIDTH * 0.65
RACK_START_Y = TABLE_Y + TABLE_HEIGHT * 0.5
