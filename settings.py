class Settings:
    """Alien Invasion oyunu üçün bütün parametrləri saxlayan sinif."""
    
    def __init__(self):
        """Oyunun əsas parametrlərini təyin edir."""
        # Ekran ayarları
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)
        
        # Gəmi ayarları
        self.ship_speed_factor = 1.5
        
        # Güllə (bullet) ayarları
        self.bullet_speed = 3
        self.bullet_speed_factor = 3   # Hər iki adı dəstəkləməsi üçün
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3
        
        # Yadelli (Alien) ayarları
        self.alien_speed_factor = 1
        self.fleet_drop_speed = 10
        self.fleet_direction = 1  # 1 sağa, -1 isə sola hərəkət deməkdir
