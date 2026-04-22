import arcade
import os

SPRITE_SCALE = 0.4


class Player(arcade.Sprite):
    def __init__(self, sprite_path="sprite/kitten"):
        super().__init__()

        self.sprite_path = sprite_path

        # Спрайты для анимации
        self.forward_textures = []
        self.back_textures = []
        self.left_textures = []
        self.right_textures = []

        # Загрузка спрайтов
        for i in range(1, 3):
            tex = arcade.load_texture(os.path.join(sprite_path, f"kitten_forward_{i}.png"))
            self.forward_textures.append(tex)

        for i in range(1, 3):
            tex = arcade.load_texture(os.path.join(sprite_path, f"kitten_back_{i}.png"))
            self.back_textures.append(tex)

        for i in range(1, 6):
            tex = arcade.load_texture(os.path.join(sprite_path, f"kitten_left_{i}.png"))
            self.left_textures.append(tex)

        for i in range(1, 6):
            tex = arcade.load_texture(os.path.join(sprite_path, f"kitten_right_{i}.png"))
            self.right_textures.append(tex)

        # Расширенные списки для анимации вперёд/назад
        self.forward_animated = []
        self.back_animated = []

        for _ in range(3):
            self.forward_animated.append(self.forward_textures[0])
        for _ in range(3):
            self.forward_animated.append(self.forward_textures[1])

        for _ in range(3):
            self.back_animated.append(self.back_textures[0])
        for _ in range(3):
            self.back_animated.append(self.back_textures[1])

        # Начальная текстура
        self.texture = self.forward_animated[0]

        self.scale = SPRITE_SCALE

        # Текущее направление и анимация
        self.current_direction = "forward"
        self.current_frame = 0
        self.animation_timer = 0
        self.is_moving = False

        self.speed = 300

    def update_animation(self, delta_time):
        """Обновление анимации"""
        if not self.is_moving:
            # Стоит
            if self.current_direction == "forward":
                self.texture = self.forward_animated[0]
            elif self.current_direction == "back":
                self.texture = self.back_animated[0]
            elif self.current_direction == "left":
                self.texture = self.left_textures[0]
            elif self.current_direction == "right":
                self.texture = self.right_textures[0]
            return

        animation_speed = 6.0

        # Выбор списка текстур
        if self.current_direction == "forward":
            textures = self.forward_animated
        elif self.current_direction == "back":
            textures = self.back_animated
        elif self.current_direction == "left":
            textures = self.left_textures
            animation_speed = 5.0
        elif self.current_direction == "right":
            textures = self.right_textures
            animation_speed = 5.0
        else:
            textures = self.forward_animated

        self.animation_timer += delta_time
        frame_time = 1.0 / animation_speed

        if self.animation_timer >= frame_time:
            self.animation_timer = 0
            self.current_frame = (self.current_frame + 1) % len(textures)
            self.texture = textures[self.current_frame]

    def update_movement(self, delta_time, left, right, up, down):
        """Обновление движения"""
        dx = 0
        dy = 0

        self.is_moving = False

        if left:
            dx = -self.speed * delta_time
            self.current_direction = "left"
            self.is_moving = True
        elif right:
            dx = self.speed * delta_time
            self.current_direction = "right"
            self.is_moving = True
        elif up:
            dy = self.speed * delta_time
            self.current_direction = "forward"
            self.is_moving = True
        elif down:
            dy = -self.speed * delta_time
            self.current_direction = "back"
            self.is_moving = True

        self.center_x += dx
        self.center_y += dy
        self.update_animation(delta_time)