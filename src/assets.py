import pygame
import os


# Путь к папке проекта
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSET_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "assets"))

# ЗАГРУЗКА ИЗОБРАЖЕНИЙ

def get_asset_path(rel_path):
    return os.path.join(ASSET_PATH, *rel_path.split("/"))


def load_image(rel_path, size):
    full_path = get_asset_path(rel_path)

    if not os.path.exists(full_path):
        raise FileNotFoundError(
            f"Не найдено изображение: {full_path}"
        )

    image = pygame.image.load(full_path).convert_alpha()

    # Обрезаем пустые прозрачные края
    trim = image.get_bounding_rect()

    if trim.width > 0 and trim.height > 0:
        image = image.subsurface(trim).copy()

    return pygame.transform.smoothscale(image, size)


def load_background(rel_path, size):
    full_path = get_asset_path(rel_path)

    if not os.path.exists(full_path):
        raise FileNotFoundError(
            f"Не найден фон: {full_path}"
        )

    image = pygame.image.load(full_path).convert()

    return pygame.transform.smoothscale(image, size)

# РАЗДЕЛЕНИЕ SPRITE SHEET

def split_strip(rel_path, frames, target_height=115):
    full_path = get_asset_path(rel_path)

    if not os.path.exists(full_path):
        raise FileNotFoundError(
            f"Не найден sprite sheet: {full_path}"
        )

    sheet = pygame.image.load(full_path).convert_alpha()

    fw = sheet.get_width() // frames
    fh = sheet.get_height()

    result = []

    for i in range(frames):
        frame = sheet.subsurface(
            (i * fw, 0, fw, fh)
        ).copy()

        trim = frame.get_bounding_rect()

        if trim.width > 0 and trim.height > 0:
            frame = frame.subsurface(trim).copy()

        ratio = target_height / frame.get_height()

        new_w = max(1, int(frame.get_width() * ratio))

        frame = pygame.transform.smoothscale(
            frame,
            (new_w, target_height)
        )

        result.append(frame)

    return result

# АНИМАЦИИ ИГРОКА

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


# ЖИВОТНЫЕ ИГРОВОГО МИРА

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


# ЗАГРУЗКА ВСЕХ ЖИВОТНЫХ

def load_all_animals():

    loaded = {}

    for name, (path, size, offset_y) in ANIMAL_DB.items():

        loaded[name] = {
            "image": load_image(path, size),
            "offset_y": offset_y
        }

    return loaded
