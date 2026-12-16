import pygame
from settings import *
from assets import load_player_animations

class Player:
    def __init__(self, ground_y=565):
        self.ground_y = ground_y
        self.anims = load_player_animations()
        self.state = "idle"
        self.frame_index = 0
        self.anim_timer = 0

        self.image = self.anims["idle"][0]
        self.rect = pygame.Rect(150, 0, 60, 115)
        self.rect.bottom = self.ground_y

        self.velocity_x = 0.0
        self.velocity_y = 0.0
        self.acceleration = 0.85
        self.friction = 0.82
        self.walk_speed = 4.0
        self.run_speed = 6.0
        self.on_ground = True
        self.is_crouching = False
        self.facing_right = True

        # Режим активного фотоаппарата в руках (включается/выключается на E)
        self.camera_mode = False

    def update(self, keys, dt):
        self.is_crouching = (keys[pygame.K_s] or keys[pygame.K_DOWN]) and self.on_ground
        is_running = (keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]) and not self.is_crouching and not self.camera_mode
        max_spd = self.run_speed if is_running else (2.5 if (self.is_crouching or self.camera_mode) else self.walk_speed)

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.velocity_x -= self.acceleration
            self.facing_right = False
        elif keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.velocity_x += self.acceleration
            self.facing_right = True
        else:
            self.velocity_x *= self.friction
            if abs(self.velocity_x) < 0.2:
                self.velocity_x = 0

        self.velocity_x = max(-max_spd, min(self.velocity_x, max_spd))
        self.rect.x += int(self.velocity_x)

        if (keys[pygame.K_SPACE] or keys[pygame.K_w] or keys[pygame.K_UP]) and self.on_ground:
            self.velocity_y = JUMP_POWER
            self.on_ground = False
            self.is_crouching = False

        if not (keys[pygame.K_SPACE] or keys[pygame.K_w] or keys[pygame.K_UP]) and self.velocity_y < -4:
            self.velocity_y *= 0.85

        self.velocity_y += GRAVITY
        self.rect.y += int(self.velocity_y)

        if self.rect.bottom >= self.ground_y:
            self.rect.bottom = self.ground_y
            self.velocity_y = 0
            self.on_ground = True

        self.rect.left = max(0, self.rect.left)
        self.rect.right = min(WORLD_WIDTH, self.rect.right)

        old_bottom = self.rect.bottom
        self.rect.height = 80 if self.is_crouching else 115
        self.rect.bottom = old_bottom

        # Если камера в руках — игрок держит её перед собой
        if self.camera_mode:
            new_state = "camera_crouch" if self.is_crouching else "camera_stand"
        elif not self.on_ground:
            new_state = "jump"
        elif self.is_crouching:
            new_state = "crouch"
        elif abs(self.velocity_x) > 6.0:
            new_state = "run"
        elif abs(self.velocity_x) > 0.5:
            new_state = "walk"
        else:
            new_state = "idle"

        if new_state != self.state:
            self.state = new_state
            self.frame_index = 0
            self.anim_timer = 0

        self.animate(dt)

    def animate(self, dt):
        frames = self.anims[self.state]
        speed = 70 if self.state in ("run", "walk") else 160
        self.anim_timer += dt
        if self.anim_timer >= speed:
            self.anim_timer = 0
            self.frame_index = (self.frame_index + 1) % len(frames)
        self.image = frames[self.frame_index]

    def draw(self, screen, camera_x):
        img = self.image
        if not self.facing_right:
            img = pygame.transform.flip(img, True, False)

        shadow = pygame.Surface((56, 12), pygame.SRCALPHA)
        pygame.draw.ellipse(shadow, (0, 0, 0, 100), shadow.get_rect())
        screen.blit(shadow, (self.rect.centerx - 28 - camera_x, self.ground_y - 4))

        draw_rect = img.get_rect(midbottom=(self.rect.centerx - camera_x, self.rect.bottom + 2))
        screen.blit(img, draw_rect)
