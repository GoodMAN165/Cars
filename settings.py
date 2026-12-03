class Settings:

    def __init__(self):
        self.width = 1280
        self.height = 720
        self.title = "Машинка"
        self.fullscreen = False
        self.resizable = True
        self.fps = 60
        self.bg_color = (30, 30, 40)

        self.tile_size = 40
        self.wall_color = (90, 90, 120)



        self.player_color = (220, 60, 60)
        self.car_length = 50
        self.car_width = 30

        self.car_acceleration = 350
        self.car_brake = 700
        self.car_friction = 220
        self.car_max_speed = 450
        self.car_max_reverse = 150
        self.car_turn_speed = 170



        self.coin_color = (255, 215, 0)
        self.coin_size = 20
        self.coin_min_dist = 200
        self.coin_max_dist = 600
        self.font_size = 36
        self.text_color = (240, 240, 240)