import arcade
import os


class VisionSystem:
    def __init__(self, sprite_path="sprite/radius"):
        """
        Система радиуса зрения

        Параметры:
        - sprite_path: путь к папке со спрайтами view_radius_1 ... view_radius_7
        """
        # Загружаем текстуры радиусов (7 штук)
        self.radius_textures = []
        for i in range(1, 8):
            tex = arcade.load_texture(os.path.join(sprite_path, f"view_radius_{i}.png"))
            # Уменьшаем спрайт в 2 раза
            tex = arcade.Texture(tex.name, tex.image, scale=0.5)
            self.radius_textures.append(tex)

        # Текущий индекс радиуса (7 - самый большой, 1 - самый маленький)
        self.current_index = 6  # view_radius_7 (индекс 6)

        # Таймер для автоматического сужения
        self.shrink_timer = 0
        self.shrink_interval = 3.0  # сужение раз в 3 секунды

        # Таймер для анимации расширения при нажатии F
        self.expand_timer = 0
        self.expand_duration = 0.2  # смена кадра раз в 0.2 секунды
        self.is_expanding = False
        self.expand_steps = 0  # на сколько ступеней расширяем
        self.remaining_steps = 0

        # Текущая текстура
        self.texture = self.radius_textures[self.current_index]

        # Размеры текстуры
        self.width = self.texture.width
        self.height = self.texture.height

    def update(self, delta_time):
        """Обновление радиуса зрения (вызывается в on_update)"""

        # Обработка расширения (при нажатии F)
        if self.is_expanding:
            self.expand_timer += delta_time
            if self.expand_timer >= self.expand_duration:
                self.expand_timer = 0
                if self.remaining_steps > 0:
                    # Увеличиваем радиус на 1 ступень
                    new_index = min(self.current_index + 1, len(self.radius_textures) - 1)
                    if new_index != self.current_index:
                        self.current_index = new_index
                        self.texture = self.radius_textures[self.current_index]
                    self.remaining_steps -= 1
                else:
                    self.is_expanding = False

        # Автоматическое сужение (раз в 3 секунды)
        if not self.is_expanding:  # не сужаем во время расширения
            self.shrink_timer += delta_time
            if self.shrink_timer >= self.shrink_interval:
                self.shrink_timer = 0
                # Уменьшаем радиус на 1 ступень
                new_index = max(self.current_index - 1, 0)
                if new_index != self.current_index:
                    self.current_index = new_index
                    self.texture = self.radius_textures[self.current_index]

    def expand_radius(self):
        """Вызывается при нажатии F - увеличивает радиус на 3 ступени"""
        # Сколько ступеней можем расшириться
        max_steps = (len(self.radius_textures) - 1) - self.current_index
        steps_to_expand = min(3, max_steps)

        if steps_to_expand > 0:
            self.is_expanding = True
            self.remaining_steps = steps_to_expand
            self.expand_timer = 0

    def draw(self, center_x, center_y, zoom=1.0):
        """Рисует радиус зрения поверх карты"""
        if self.texture is None:
            return

        # Масштаб с учётом зума камеры
        scale = 1.0 * zoom

        # Рисуем текстуру радиуса
        self.texture.draw_scaled(center_x, center_y, scale=scale)

    def get_current_radius_level(self):
        """Возвращает текущий уровень радиуса (1-7)"""
        return self.current_index + 1

    def is_max_radius(self):
        """Проверка, максимальный ли радиус"""
        return self.current_index == len(self.radius_textures) - 1

    def is_min_radius(self):
        """Проверка, минимальный ли радиус"""
        return self.current_index == 0