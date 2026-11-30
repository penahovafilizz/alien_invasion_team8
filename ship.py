import pygame

class Ship:
    """Oyunçunun idarə etdiyi kosmik gəmi sinfi."""
    
    def __init__(self, ai_settings, screen):
        """Gəmini və onun başlanğıc mövqeyini təyin edir."""
        self.screen = screen
        self.ai_settings = ai_settings
        
        # Gəmi şəklini yükləmək (öz fayl yolunuz)
        image_path = r"C:\Users\Cahandar\Desktop\Project\images\ship.png"
        self.image = pygame.image.load(image_path).convert_alpha()
        
        # Gəminin ölçüsünü burada dəyişə bilərsən (məsələn: 60x60 piksel)
        self.image = pygame.transform.scale(self.image, (60, 60))
        
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()
        
        # Hər yeni gəmi ekranın aşağı mərkəzində yerləşir
        self.rect.centerx = self.screen_rect.centerx
        self.rect.bottom = self.screen_rect.bottom
        
        # Gəminin mərkəzi üçün onluq (float) dəyər saxlayırıq
        self.center = float(self.rect.centerx)
        
        # Hərəkət bayraqları
        self.moving_right = False
        self.moving_left = False
        
    def update(self):
        """Hərəkət bayraqlarına əsasən gəminin mövqeyini yeniləyir."""
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.center += self.ai_settings.ship_speed_factor
        if self.moving_left and self.rect.left > 0:
            self.center -= self.ai_settings.ship_speed_factor
            
        # rect obyektini self.center-ə uyğunlaşdırırıq
        self.rect.centerx = self.center
        
    def blitme(self):
        """Gəmini cari mövqeyində çəkir."""
        self.screen.blit(self.image, self.rect)
