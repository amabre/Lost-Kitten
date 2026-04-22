import arcade
from arcade.camera import Camera2D
from player import Player
from vision import VisionSystem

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
        self.vision = None
        self.map_loaded = False

        self.left_pressed = False
        self.right_pressed = False
        self.up_pressed = False
        self.down_pressed = False

        self.zoom_in_pressed = False
        self.zoom_out_pressed = False

    def setup(self):
        self.camera = Camera2D()
        self.camera.zoom = 1.0

        try:
            self.tile_map = arcade.load_tilemap("map.tmx")
            self.scene = arcade.Scene.from_tilemap(self.tile_map)

            self.player_list = arcade.SpriteList()

            self.player = Player()
            map_width = self.tile_map.width * self.tile_map.tile_width
            map_height = self.tile_map.height * self.tile_map.tile_height
            self.player.center_x = map_width // 2
            self.player.center_y = map_height // 2
            self.player_list.append(self.player)

            self.vision = VisionSystem()
            self.vision.center_x = self.player.center_x
            self.vision.center_y = self.player.center_y
            self.player_list.append(self.vision)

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
            self.player_list.draw()

    def on_update(self, delta_time):
        if not self.map_loaded:
            return

        # Синхронизируем позицию vision с котёнком
        self.vision.center_x = self.player.center_x
        self.vision.center_y = self.player.center_y
        self.vision.update(delta_time)

        self.player.update_movement(
            delta_time,
            self.left_pressed,
            self.right_pressed,
            self.up_pressed,
            self.down_pressed
        )

        self.camera.position = (self.player.center_x, self.player.center_y)

        if self.zoom_in_pressed:
            self.camera.zoom += ZOOM_SPEED
        if self.zoom_out_pressed:
            self.camera.zoom -= ZOOM_SPEED

        if self.camera.zoom < MIN_ZOOM:
            self.camera.zoom = MIN_ZOOM
        if self.camera.zoom > MAX_ZOOM:
            self.camera.zoom = MAX_ZOOM

    def on_key_press(self, key, modifiers):
        if key == arcade.key.A:
            self.left_pressed = True
        elif key == arcade.key.D:
            self.right_pressed = True
        elif key == arcade.key.W:
            self.up_pressed = True
        elif key == arcade.key.S:
            self.down_pressed = True
        elif key == arcade.key.Q:
            self.zoom_in_pressed = True
        elif key == arcade.key.E:
            self.zoom_out_pressed = True
        elif key == arcade.key.F:
            self.vision.expand_radius()
            print("Мяу! Радиус зрения расширяется!")

    def on_key_release(self, key, modifiers):
        if key == arcade.key.A:
            self.left_pressed = False
        elif key == arcade.key.D:
            self.right_pressed = False
        elif key == arcade.key.W:
            self.up_pressed = False
        elif key == arcade.key.S:
            self.down_pressed = False
        elif key == arcade.key.Q:
            self.zoom_in_pressed = False
        elif key == arcade.key.E:
            self.zoom_out_pressed = False