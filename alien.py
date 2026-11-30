import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    """Ekrandakı tək bir yadellini təmsil edən sinif."""
    
    def __init__(self, ai_settings, screen):
        """Yadellini başladır və başlanğıc mövqeyini təyin edir."""
        super().__init__()
        self.screen = screen
        self.ai_settings = ai_settings
        
        # Şəkil faylının yolu
        image_path = r"C:\Users\Cahandar\Desktop\Project\images\alien.png"
        self.image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(self.image, (40, 40))
        
        self.rect = self.image.get_rect()
        
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        
        self.x = float(self.rect.x)
        
    def check_edges(self):
        """Əgər yadelli ekranın kənarındadırsa, True qaytarır."""
        screen_rect = self.screen.get_rect()
        if self.rect.right >= screen_rect.right:
            return True
        elif self.rect.left <= 0:
            return True

    def update(self):
        """Yadellini sağa və ya sola hərəkət etdirir."""
        self.x += (self.ai_settings.alien_speed_factor * 
                        self.ai_settings.fleet_direction)
        self.rect.x = self.x

    def blitme(self):
        """Yadellini cari mövqeyində çəkir."""
        self.screen.blit(self.image, self.rect)
