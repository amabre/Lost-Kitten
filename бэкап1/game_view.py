import arcade
from arcade.camera import Camera2D
from player import Player

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 600

CAMERA_SPEED = 500
ZOOM_SPEED = 0.05
MIN_ZOOM = 0.5
MAX_ZOOM = 2.0


class GameWindow(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, "Lost Kitten")

        self.tile_map = None
        self.scene = None
        self.camera = None
        self.player = None
        self.player_list = None
        self.map_loaded = False

        # Состояние клавиш для движения котёнка
        self.left_pressed = False
        self.right_pressed = False
        self.up_pressed = False
        self.down_pressed = False

        # Состояние клавиш для зума
        self.zoom_in_pressed = False
        self.zoom_out_pressed = False

    def setup(self):
        self.camera = Camera2D()
        self.camera.zoom = 1.0

        try:
            # Загружаем карту
            self.tile_map = arcade.load_tilemap("map.tmx")
            self.scene = arcade.Scene.from_tilemap(self.tile_map)

            # Создаём SpriteList для котёнка
            self.player_list = arcade.SpriteList()

            # Создаём котёнка
            self.player = Player()

            # Ставим котёнка в центр карты
            map_width = self.tile_map.width * self.tile_map.tile_width
            map_height = self.tile_map.height * self.tile_map.tile_height
            self.player.center_x = map_width // 2
            self.player.center_y = map_height // 2

            # Добавляем котёнка в SpriteList
            self.player_list.append(self.player)

            self.map_loaded = True
            print("Карта и котёнок успешно загружены!")
        except Exception as e:
            print(f"Ошибка загрузки: {e}")
            self.map_loaded = False

    def on_draw(self):
        self.clear()

        if not self.map_loaded:
            arcade.draw_text("Карта не загружена!",
                             SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2,
                             arcade.color.WHITE, 20, anchor_x="center")
            return

        with self.camera.activate():
            self.scene.draw()
            self.player_list.draw()  # ← здесь теперь SpriteList, а не player.draw()

    def on_update(self, delta_time):
        if not self.map_loaded:
            return

        # Движение котёнка
        self.player.update_movement(
            delta_time,
            self.left_pressed,
            self.right_pressed,
            self.up_pressed,
            self.down_pressed
        )

        # Камера следует за котёнком
        self.camera.position = (self.player.center_x, self.player.center_y)

        # Зум
        if self.zoom_in_pressed:
            self.camera.zoom += ZOOM_SPEED
        if self.zoom_out_pressed:
            self.camera.zoom -= ZOOM_SPEED

        if self.camera.zoom < MIN_ZOOM:
            self.camera.zoom = MIN_ZOOM
        if self.camera.zoom > MAX_ZOOM:
            self.camera.zoom = MAX_ZOOM

    def on_key_press(self, key, modifiers):
        # Движение котёнка
        if key == arcade.key.A:
            self.left_pressed = True
        elif key == arcade.key.D:
            self.right_pressed = True
        elif key == arcade.key.W:
            self.up_pressed = True
        elif key == arcade.key.S:
            self.down_pressed = True

        # Зум
        elif key == arcade.key.Q:
            self.zoom_in_pressed = True
        elif key == arcade.key.E:
            self.zoom_out_pressed = True

    def on_key_release(self, key, modifiers):
        # Движение котёнка
        if key == arcade.key.A:
            self.left_pressed = False
        elif key == arcade.key.D:
            self.right_pressed = False
        elif key == arcade.key.W:
            self.up_pressed = False
        elif key == arcade.key.S:
            self.down_pressed = False

        # Зум
        elif key == arcade.key.Q:
            self.zoom_in_pressed = False
        elif key == arcade.key.E:
            self.zoom_out_pressed = False