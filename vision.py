import arcade
import os
from arcade.gl import context

SPRITE_SCALE = 0.5


class VisionSystem(arcade.Sprite):
    def __init__(self, sprite_path="sprite/radius"):
        super().__init__()

        # Загружаем текстуры радиусов (7 штук)
        self.radius_textures = []
        for i in range(1, 8):
            tex = arcade.load_texture(os.path.join(sprite_path, f"view_radius_{i}.png"))
            self.radius_textures.append(tex)

        # Текущий индекс (6 = view_radius_7, самый большой)
        self.current_index = 6
        self.texture = self.radius_textures[self.current_index]
        self.scale = SPRITE_SCALE

        # Таймер для автоматического сужения
        self.shrink_timer = 0
        self.shrink_interval = 1.0

        # Таймер для расширения при нажатии F
        self.expand_timer = 0
        self.expand_duration = 0.2
        self.is_expanding = False
        self.remaining_steps = 0

    def draw(self, **kwargs):
        """Переопределяем метод draw для установки режима Multiply"""
        ctx = arcade.get_window().ctx

        # Сохраняем текущий режим смешивания
        old_blend_func = ctx.blend_func

        # Включаем режим смешивания
        ctx.enable_only(ctx.BLEND)

        # Устанавливаем режим Multiply:
        # source = DST_COLOR (цвет фона), destination = ZERO
        # Импортируем константы OpenGL
        from pyglet.gl import GL_DST_COLOR, GL_ZERO
        ctx.blend_func = (GL_DST_COLOR, GL_ZERO)

        # Рисуем спрайт
        super().draw(**kwargs)

        # Восстанавливаем стандартный режим смешивания
        ctx.blend_func = (0x0306, 0x0000)

    def update(self, delta_time):
        """Обновление радиуса зрения"""

        # Обработка расширения (при нажатии F)
        if self.is_expanding:
            self.expand_timer += delta_time
            if self.expand_timer >= self.expand_duration:
                self.expand_timer = 0
                if self.remaining_steps > 0:
                    new_index = min(self.current_index + 1, 6)
                    if new_index != self.current_index:
                        self.current_index = new_index
                        self.texture = self.radius_textures[self.current_index]
                    self.remaining_steps -= 1
                else:
                    self.is_expanding = False

        # Автоматическое сужение
        if not self.is_expanding:
            self.shrink_timer += delta_time
            if self.shrink_timer >= self.shrink_interval:
                self.shrink_timer = 0
                new_index = max(self.current_index - 1, 0)
                if new_index != self.current_index:
                    self.current_index = new_index
                    self.texture = self.radius_textures[self.current_index]

    def expand_radius(self):
        """Вызывается при нажатии F - увеличивает радиус на 3 ступени"""
        max_steps = 6 - self.current_index
        steps_to_expand = min(3, max_steps)
        if steps_to_expand > 0:
            self.is_expanding = True
            self.remaining_steps = steps_to_expand
            self.expand_timer = 0