import pygame
import random
import math
import colorsys

pygame.init()

WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Quantum Dots - Manipulate Reality")
clock = pygame.time.Clock()

class QuantumDot:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vx = random.uniform(-2, 2)
        self.vy = random.uniform(-2, 2)
        self.energy = random.uniform(50, 150)
        self.max_energy = self.energy
        self.radius = max(3, self.energy / 30)
        self.hue = random.uniform(0, 1)
        self.pulse = 0
        self.collected = False
        
    def update(self, mouse_x, mouse_y, field_strength):
        if self.collected:
            return
            
        # Quantum attraction to mouse
        dx = mouse_x - self.x
        dy = mouse_y - self.y
        dist = math.sqrt(dx*dx + dy*dy)
        
        if dist > 0:
            force = field_strength / (dist * 0.01 + 1)
            self.vx += (dx / dist) * force * 0.02
            self.vy += (dy / dist) * force * 0.02
        
        # Quantum uncertainty
        self.vx += random.uniform(-0.1, 0.1)
        self.vy += random.uniform(-0.1, 0.1)
        
        # Velocity damping
        self.vx *= 0.98
        self.vy *= 0.98
        
        self.x += self.vx
        self.y += self.vy
        
        # Boundary bounce with energy loss
        if self.x <= self.radius or self.x >= WIDTH - self.radius:
            self.vx *= -0.7
            self.energy *= 0.95
        if self.y <= self.radius or self.y >= HEIGHT - self.radius:
            self.vy *= -0.7
            self.energy *= 0.95
            
        self.x = max(self.radius, min(WIDTH - self.radius, self.x))
        self.y = max(self.radius, min(HEIGHT - self.radius, self.y))
        
        # Energy decay
        self.energy *= 0.999
        self.radius = max(2, self.energy / 30)
        self.pulse += 0.2
        
    def draw(self, screen):
        if self.collected:
            return
            
        # Rainbow color based on energy
        color_intensity = self.energy / self.max_energy
        rgb = colorsys.hsv_to_rgb(self.hue, 1, color_intensity)
        color = tuple(int(c * 255) for c in rgb)
        
        # Pulsing effect
        pulse_radius = self.radius + math.sin(self.pulse) * 2
        
        # Glow effect
        for i in range(3):
            alpha_color = (*color, max(0, 100 - i * 30))
            glow_surf = pygame.Surface((pulse_radius * 4, pulse_radius * 4), pygame.SRCALPHA)
            pygame.draw.circle(glow_surf, alpha_color, 
                             (pulse_radius * 2, pulse_radius * 2), 
                             pulse_radius + i * 2)
            screen.blit(glow_surf, (self.x - pulse_radius * 2, self.y - pulse_radius * 2))
        
        pygame.draw.circle(screen, color, (int(self.x), int(self.y)), int(pulse_radius))

class EntropyWave:
    def __init__(self):
        self.x = random.choice([0, WIDTH])
        self.y = random.uniform(0, HEIGHT)
        self.vx = random.uniform(-3, 3)
        self.vy = random.uniform(-3, 3)
        self.size = random.uniform(20, 40)
        self.life = 255
        
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.life -= 2
        self.size += 0.5
        
    def draw(self, screen):
        if self.life <= 0:
            return
        alpha = max(0, self.life)
        color = (255, 50, 50, alpha)
        wave_surf = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
        pygame.draw.circle(wave_surf, color, (int(self.size), int(self.size)), int(self.size))
        screen.blit(wave_surf, (self.x - self.size, self.y - self.size))

def main():
    dots = [QuantumDot(random.uniform(50, WIDTH-50), random.uniform(50, HEIGHT-50)) for _ in range(15)]
    entropy_waves = []
    score = 0
    field_strength = 100
    wave_timer = 0
    font = pygame.font.Font(None, 36)
    
    running = True
    while running:
        dt = clock.tick(60)
        mouse_x, mouse_y = pygame.mouse.get_pos()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    # Quantum burst - collect nearby dots
                    for dot in dots:
                        dx = mouse_x - dot.x
                        dy = mouse_y - dot.y
                        dist = math.sqrt(dx*dx + dy*dy)
                        if dist < 80 and not dot.collected:
                            dot.collected = True
                            score += int(dot.energy)
                            field_strength += 5
        
        # Update dots
        for dot in dots:
            dot.update(mouse_x, mouse_y, field_strength)
            
        # Spawn entropy waves
        wave_timer += dt
        if wave_timer > 2000:  # Every 2 seconds
            entropy_waves.append(EntropyWave())
            wave_timer = 0
            
        # Update entropy waves
        entropy_waves = [wave for wave in entropy_waves if wave.life > 0]
        for wave in entropy_waves:
            wave.update()
            # Check collision with dots
            for dot in dots:
                if not dot.collected:
                    dx = wave.x - dot.x
                    dy = wave.y - dot.y
                    dist = math.sqrt(dx*dx + dy*dy)
                    if dist < wave.size + dot.radius:
                        dot.energy *= 0.5  # Entropy reduces energy
        
        # Spawn new dots when old ones fade
        dots = [dot for dot in dots if dot.energy > 10 or dot.collected]
        while len([d for d in dots if not d.collected]) < 12:
            dots.append(QuantumDot(random.uniform(50, WIDTH-50), random.uniform(50, HEIGHT-50)))
        
        # Draw everything
        screen.fill((5, 5, 15))  # Deep space background
        
        # Draw quantum field lines
        for i in range(0, WIDTH, 50):
            for j in range(0, HEIGHT, 50):
                dx = mouse_x - i
                dy = mouse_y - j
                dist = math.sqrt(dx*dx + dy*dy)
                if dist > 0:
                    intensity = min(255, field_strength / (dist * 0.1 + 1))
                    color = (0, int(intensity * 0.3), int(intensity * 0.6))
                    if intensity > 20:
                        pygame.draw.line(screen, color, (i, j), 
                                       (i + dx/dist * 10, j + dy/dist * 10), 1)
        
        for dot in dots:
            dot.draw(screen)
            
        for wave in entropy_waves:
            wave.draw(screen)
        
        # Draw UI
        score_text = font.render(f"Quantum Energy: {score}", True, (255, 255, 255))
        field_text = font.render(f"Field Strength: {int(field_strength)}", True, (100, 255, 100))
        instruction_text = font.render("SPACE: Quantum Burst | Mouse: Manipulate Field", True, (200, 200, 200))
        
        screen.blit(score_text, (10, 10))
        screen.blit(field_text, (10, 50))
        screen.blit(instruction_text, (10, HEIGHT - 30))
        
        pygame.display.flip()
    
    pygame.quit()

if __name__ == "__main__":
    main()