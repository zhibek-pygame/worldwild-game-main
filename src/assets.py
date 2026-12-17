import pygame
import os


# ==========================================
# ПУТИ К ПАПКАМ
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ASSET_PATH = os.path.abspath(
    os.path.join(BASE_DIR, "..", "assets")
)


def get_asset_path(rel_path):
    return os.path.join(
        ASSET_PATH,
        *rel_path.replace("\\", "/").split("/")
    )


# ==========================================
# ЗАГРУЗКА ИЗОБРАЖЕНИЙ
# ==========================================

def load_image(rel_path, size, required=True):

    full_path = get_asset_path(rel_path)

    if not os.path.isfile(full_path):

        if required:
            raise FileNotFoundError(
                f"Не найдено изображение: {full_path}"
            )

        print(f"[WARNING] Изображение отсутствует: {full_path}")
        return None

    try:
        image = pygame.image.load(full_path).convert_alpha()

        # Обрезаем прозрачные края
        trim = image.get_bounding_rect()

        if trim.width > 0 and trim.height > 0:
            image = image.subsurface(trim).copy()

        if size:
            image = pygame.transform.smoothscale(
                image,
                size
            )

        return image

    except pygame.error as error:
        raise RuntimeError(
            f"Ошибка загрузки изображения {full_path}: {error}"
        )


def load_background(rel_path, size):

    full_path = get_asset_path(rel_path)

    if not os.path.isfile(full_path):
        raise FileNotFoundError(
            f"Не найден фон: {full_path}"
        )

    try:
        image = pygame.image.load(full_path).convert()

        return pygame.transform.smoothscale(
            image,
            size
        )

    except pygame.error as error:
        raise RuntimeError(
            f"Ошибка загрузки фона: {error}"
        )


# ==========================================
# РАЗДЕЛЕНИЕ SPRITE SHEET
# ==========================================

def split_strip(rel_path, frames, target_height=115):

    full_path = get_asset_path(rel_path)

    if not os.path.isfile(full_path):
        raise FileNotFoundError(
            f"Не найден Sprite Sheet: {full_path}"
        )

    if frames <= 0:
        raise ValueError("Количество кадров должно быть больше 0")

    sheet = pygame.image.load(full_path).convert_alpha()

    sheet_width = sheet.get_width()
    sheet_height = sheet.get_height()

    if sheet_width < frames:
        raise ValueError(
            f"В Sprite Sheet недостаточно ширины для {frames} кадров"
        )

    frame_width = sheet_width // frames

    result = []

    for i in range(frames):

        frame = sheet.subsurface(
            (
                i * frame_width,
                0,
                frame_width,
                sheet_height
            )
        ).copy()

        trim = frame.get_bounding_rect()

        if trim.width > 0 and trim.height > 0:
            frame = frame.subsurface(trim).copy()

        if frame.get_height() == 0:
            continue

        ratio = target_height / frame.get_height()

        new_width = max(
            1,
            int(frame.get_width() * ratio)
        )

        frame = pygame.transform.smoothscale(
            frame,
            (new_width, target_height)
        )

        result.append(frame)

    if not result:
        raise ValueError(
            f"Не удалось получить кадры из {rel_path}"
        )

    return result


# ==========================================
# АНИМАЦИИ ИГРОКА
# ==========================================

def load_player_animations():

    idle_walk = split_strip(
        "art/player_idle_walk_strip.png",
        9,
        115
    )

    run_jump = split_strip(
        "art/player_run_jump_strip.png",
        9,
        115
    )

    crouch_cam = split_strip(
        "art/player_crouch_camera_strip.png",
        9,
        85
    )

    if len(idle_walk) < 9:
        raise ValueError("Недостаточно кадров idle/walk")

    if len(run_jump) < 9:
        raise ValueError("Недостаточно кадров run/jump")

    if len(crouch_cam) < 7:
        raise ValueError("Недостаточно кадров crouch/camera")

    return {

        "idle": idle_walk[:3],

        "walk": idle_walk[3:],

        "run": run_jump[:5],

        "jump": run_jump[5:],

        "crouch": [
            crouch_cam[1],
            crouch_cam[2]
        ],

        "camera_stand": [
            crouch_cam[4]
        ],

        "camera_crouch": [
            crouch_cam[6]
        ]

    }


# ==========================================
# БАЗА ЖИВОТНЫХ
# ==========================================

ANIMAL_DB = {

    "Lion": (
        "art/animal_lion.png",
        (150, 115),
        0
    ),

    "Lioness": (
        "art/animal_lioness.png",
        (140, 105),
        0
    ),

    "Zebra": (
        "art/animal_zebra.png",
        (140, 115),
        0
    ),

    "Giraffe": (
        "art/animal_giraffe.png",
        (115, 180),
        0
    ),

    "Elephant": (
        "art/animal_elephant.png",
        (175, 140),
        0
    ),

    "Rhino": (
        "art/animal_rhino.png",
        (160, 115),
        0
    ),

    "Hippo": (
        "art/animal_hippo.png",
        (155, 105),
        0
    ),

    "Leopard": (
        "art/animal_leopard.png",
        (140, 95),
        0
    ),

    "Crocodile": (
        "art/animal_crocodile.png",
        (165, 65),
        0
    ),

    "Antelope": (
        "art/animal_antelope.png",
        (130, 115),
        0
    ),

    "Gazelle": (
        "art/animal_gazelle.png",
        (120, 105),
        0
    ),

    "Wildebeest": (
        "art/animal_wildebeest.png",
        (145, 115),
        0
    ),

    "Flamingo": (
        "art/animal_flamingo.png",
        (90, 120),
        0
    ),

    "Parrot": (
        "art/animal_parrot.png",
        (75, 75),
        160
    ),

    "Eagle": (
        "art/animal_eagle.png",
        (95, 85),
        180
    ),

    "Monkey": (
        "art/animal_monkey.png",
        (85, 80),
        0
    ),

    "Baboon": (
        "art/animal_baboon.png",
        (95, 95),
        0
    ),

    "Turtle": (
        "art/animal_turtle.png",
        (85, 55),
        0
    )

}


# ==========================================
# ЗАГРУЗКА ВСЕХ ЖИВОТНЫХ
# ==========================================

def load_all_animals():

    loaded = {}

    for name, (path, size, offset_y) in ANIMAL_DB.items():

        image = load_image(
            path,
            size,
            required=False
        )

        if image is None:
            continue

        loaded[name] = {

            "image": image,

            "offset_y": offset_y

        }

    print(
        f"[ASSETS] Загружено животных: "
        f"{len(loaded)} / {len(ANIMAL_DB)}"
    )

    return loaded