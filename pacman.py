import pygame
import sys
from collections import deque
import random
import os

# Initialize Pygame
pygame.init()
pygame.mixer.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
CELL_SIZE = 30
FPS = 8

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
PINK = (255, 184, 255)
CYAN = (0, 255, 255)
ORANGE = (255, 165, 0)
GRAY = (100, 100, 100)
LIGHT_GRAY = (180, 180, 180)

# Maze layout (1 = wall, 0 = path, 2 = pellet)
MAZE = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 1, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 2, 1, 2, 1, 1, 1, 1, 1, 1, 2, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 1, 2, 2, 2, 1, 1, 2, 2, 2, 1, 2, 2, 2, 2, 1],
    [1, 1, 1, 1, 2, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 2, 1, 1, 1, 1],
    [1, 1, 1, 1, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 1, 1, 1, 1],
    [1, 1, 1, 1, 2, 1, 0, 1, 1, 0, 0, 1, 1, 0, 1, 2, 1, 1, 1, 1],
    [0, 0, 0, 0, 2, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 2, 0, 0, 0, 0],
    [1, 1, 1, 1, 2, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 2, 1, 1, 1, 1],
    [1, 1, 1, 1, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 1, 1, 1, 1],
    [1, 1, 1, 1, 2, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 2, 1, 1, 1, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 2, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1, 2, 2, 1],
    [1, 1, 2, 1, 2, 1, 2, 1, 1, 1, 1, 1, 1, 2, 1, 2, 1, 2, 1, 1],
    [1, 2, 2, 2, 2, 1, 2, 2, 2, 1, 1, 2, 2, 2, 1, 2, 2, 2, 2, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]

class SoundManager:
    def __init__(self):
        self.sounds_muted = False
        self.menu_music = None
        self.die_sound = None
        self.load_sounds()
    
    def load_sounds(self):
        try:
            # Load menu music
            if os.path.exists('menu.mp3'):
                pygame.mixer.music.load('menu.mp3')
                pygame.mixer.music.set_volume(0.5)
                print("✅ Menu music loaded")
            else:
                print("⚠️  menu.mp3 not found")
            
            
            # Load die sound
            if os.path.exists('die.mp3'):
                self.die_sound = pygame.mixer.Sound('die.mp3')
                self.die_sound.set_volume(0.7)
                print("✅ Die sound loaded")
            else:
                print("⚠️  die.mp3 not found")
                
        except Exception as e:
            print(f"⚠️  Error loading sounds: {e}")
    
    def play_menu_music(self):
        """Play menu background music"""
        if not self.sounds_muted:
            try:
                pygame.mixer.music.play(-1)  # Loop forever
            except:
                pass
    
    def stop_menu_music(self):
        """Stop menu music"""
        try:
            pygame.mixer.music.stop()
        except:
            pass
    
    
    def play_die(self):
        """Play death sound"""
        if not self.sounds_muted and self.die_sound:
            self.die_sound.play()
    
    def toggle_mute(self):
        """Toggle mute/unmute"""
        self.sounds_muted = not self.sounds_muted
        if self.sounds_muted:
            pygame.mixer.music.pause()
        else:
            pygame.mixer.music.unpause()
        return self.sounds_muted


class Button:
    """Simple button class for menu"""
    def __init__(self, x, y, width, height, text, color, hover_color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.is_hovered = False
    
    def draw(self, screen):
        """Draw the button"""
        color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(screen, color, self.rect, border_radius=10)
        pygame.draw.rect(screen, WHITE, self.rect, 3, border_radius=10)
        
        font = pygame.font.Font(None, 48)
        text_surface = font.render(self.text, True, WHITE)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
    
    def handle_event(self, event):
        """Check if button is clicked"""
        if event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.is_hovered:
                return True
        return False


class Menu:
    """Main menu screen"""
    def __init__(self, screen, sound_manager):
        self.screen = screen
        self.sound_manager = sound_manager
        
        # Create buttons
        button_width = 300
        button_height = 70
        center_x = SCREEN_WIDTH // 2 - button_width // 2
        
        self.start_button = Button(
            center_x, 250, button_width, button_height,
            "START GAME", BLUE, CYAN
        )
        
        self.mute_button = Button(
            center_x, 350, button_width, button_height,
            "MUTE: OFF", GRAY, LIGHT_GRAY
        )
        
        # Start menu music
        self.sound_manager.play_menu_music()
    
    def handle_events(self):
        """Handle menu events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            
            # Check button clicks
            if self.start_button.handle_event(event):
                self.sound_manager.stop_menu_music()
                return "start_game"
            
            if self.mute_button.handle_event(event):
                is_muted = self.sound_manager.toggle_mute()
                self.mute_button.text = "MUTE: ON" if is_muted else "MUTE: OFF"
            
            # Also handle hover for buttons
            self.start_button.handle_event(event)
            self.mute_button.handle_event(event)
        
        return "menu"
    
    def draw(self):
        """Draw menu screen"""
        self.screen.fill(BLACK)
        
        # Draw title
        font_title = pygame.font.Font(None, 100)
        title_text = font_title.render("PAC-MAN", True, YELLOW)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 120))
        self.screen.blit(title_text, title_rect)
        
        # Draw subtitle
        font_subtitle = pygame.font.Font(None, 36)
        subtitle_text = font_subtitle.render("with AI Ghosts", True, WHITE)
        subtitle_rect = subtitle_text.get_rect(center=(SCREEN_WIDTH // 2, 170))
        self.screen.blit(subtitle_text, subtitle_rect)
        
        # Draw buttons
        self.start_button.draw(self.screen)
        self.mute_button.draw(self.screen)
        
        # Draw developer name
        font_small = pygame.font.Font(None, 28)
        dev_text = font_small.render("Developer: Navide Arshadi", True, WHITE)
        dev_rect = dev_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30))
        self.screen.blit(dev_text, dev_rect)
        
        # Draw instructions
        font_small = pygame.font.Font(None, 24)
        instructions = [
            "Use Arrow Keys to move",
            "Collect all pellets to win",
            "Avoid the ghosts!"
        ]
        for i, instruction in enumerate(instructions):
            inst_text = font_small.render(instruction, True, LIGHT_GRAY)
            inst_rect = inst_text.get_rect(center=(SCREEN_WIDTH // 2, 470 + i * 30))
            self.screen.blit(inst_text, inst_rect)
        
        pygame.display.flip()


class PacMan:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.direction = (0, 0)
        self.next_direction = (0, 0)
        
    def update(self, maze):
        # Try to change direction if requested
        new_x = self.x + self.next_direction[0]
        new_y = self.y + self.next_direction[1]
        if 0 <= new_x < len(maze[0]) and 0 <= new_y < len(maze) and maze[new_y][new_x] != 1:
            self.direction = self.next_direction
        
        # Move in current direction
        new_x = self.x + self.direction[0]
        new_y = self.y + self.direction[1]
        
        if 0 <= new_x < len(maze[0]) and 0 <= new_y < len(maze) and maze[new_y][new_x] != 1:
            self.x = new_x
            self.y = new_y
    
    def draw(self, screen):
        center_x = self.x * CELL_SIZE + CELL_SIZE // 2
        center_y = self.y * CELL_SIZE + CELL_SIZE // 2
        pygame.draw.circle(screen, YELLOW, (center_x, center_y), CELL_SIZE // 2 - 2)
        
        # Draw mouth
        mouth_angle = 45
        start_angle = mouth_angle if abs(self.direction[0]) + abs(self.direction[1]) > 0 else 0
        pygame.draw.polygon(screen, BLACK, [
            (center_x, center_y),
            (center_x + CELL_SIZE // 2 - 2, center_y - 5),
            (center_x + CELL_SIZE // 2 - 2, center_y + 5)
        ])


class Ghost:
    def __init__(self, x, y, color, name):
        self.x = x
        self.y = y
        self.color = color
        self.name = name
        self.direction = (0, 0)
        self.move_counter = 0
        self.move_delay = 1
        
    def bfs_pathfinding(self, maze, target_x, target_y):
        """Find shortest path to target using BFS"""
        queue = deque([(self.x, self.y, [])])
        visited = set()
        visited.add((self.x, self.y))
        
        while queue:
            x, y, path = queue.popleft()
            
            if x == target_x and y == target_y:
                return path
            
            for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                new_x, new_y = x + dx, y + dy
                
                if (0 <= new_x < len(maze[0]) and 0 <= new_y < len(maze) and
                    maze[new_y][new_x] != 1 and (new_x, new_y) not in visited):
                    visited.add((new_x, new_y))
                    queue.append((new_x, new_y, path + [(dx, dy)]))
        
        return []
    
    def update(self, maze, pacman):
        """AI: Move towards PacMan using pathfinding"""
        self.move_counter += 1
        if self.move_counter < self.move_delay:
            return
        self.move_counter = 0
        
        path = self.bfs_pathfinding(maze, pacman.x, pacman.y)
        
        if path:
            self.direction = path[0]
        else:
            valid_moves = []
            for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                new_x, new_y = self.x + dx, self.y + dy
                if (0 <= new_x < len(maze[0]) and 0 <= new_y < len(maze) and 
                    maze[new_y][new_x] != 1):
                    valid_moves.append((dx, dy))
            
            if valid_moves:
                self.direction = random.choice(valid_moves)
        
        new_x = self.x + self.direction[0]
        new_y = self.y + self.direction[1]
        
        if 0 <= new_x < len(maze[0]) and 0 <= new_y < len(maze) and maze[new_y][new_x] != 1:
            self.x = new_x
            self.y = new_y
    
    def draw(self, screen):
        center_x = self.x * CELL_SIZE + CELL_SIZE // 2
        center_y = self.y * CELL_SIZE + CELL_SIZE // 2
        
        # Draw ghost body
        pygame.draw.circle(screen, self.color, (center_x, center_y - 3), CELL_SIZE // 2 - 2)
        pygame.draw.rect(screen, self.color, 
                        (center_x - CELL_SIZE // 2 + 2, center_y - 3, 
                         CELL_SIZE - 4, CELL_SIZE // 2))
        
        # Draw wavy bottom
        for i in range(3):
            pygame.draw.circle(screen, self.color, 
                             (center_x - 6 + i * 6, center_y + CELL_SIZE // 2 - 3), 3)
        
        # Draw eyes
        pygame.draw.circle(screen, WHITE, (center_x - 5, center_y - 5), 4)
        pygame.draw.circle(screen, WHITE, (center_x + 5, center_y - 5), 4)
        pygame.draw.circle(screen, BLACK, (center_x - 4, center_y - 5), 2)
        pygame.draw.circle(screen, BLACK, (center_x + 6, center_y - 5), 2)


class Game:
    def __init__(self, sound_manager):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Pac-Man with AI Ghosts")
        self.clock = pygame.time.Clock()
        self.sound_manager = sound_manager
        self.maze = [row[:] for row in MAZE]
        self.pacman = PacMan(1, 1)
        
        # Create ghosts
        self.ghosts = [
            Ghost(9, 9, RED, "Blinky"),
            Ghost(10, 9, PINK, "Pinky"),
            Ghost(9, 10, CYAN, "Inky"),
            Ghost(10, 10, ORANGE, "Clyde")
        ]
        
        self.score = 0
        self.game_over = False
        self.won = False
        self.total_pellets = sum(row.count(2) for row in self.maze)
        self.die_sound_played = False
        
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.pacman.next_direction = (0, -1)
                elif event.key == pygame.K_DOWN:
                    self.pacman.next_direction = (0, 1)
                elif event.key == pygame.K_LEFT:
                    self.pacman.next_direction = (-1, 0)
                elif event.key == pygame.K_RIGHT:
                    self.pacman.next_direction = (1, 0)
                elif event.key == pygame.K_SPACE and (self.game_over or self.won):
                    return "restart"
                elif event.key == pygame.K_ESCAPE:
                    return "menu"
                elif event.key == pygame.K_m:
                    self.sound_manager.toggle_mute()
        
        return "playing"
    
    def update(self):
        if self.game_over or self.won:
            return
        
        # Update PacMan
        self.pacman.update(self.maze)
        
        # Collect pellets
        if self.maze[self.pacman.y][self.pacman.x] == 2:
            self.maze[self.pacman.y][self.pacman.x] = 0
            self.score += 10
        
        # Check if won
        if self.score >= self.total_pellets * 10:
            self.won = True
        
        # Update ghosts
        for ghost in self.ghosts:
            ghost.update(self.maze, self.pacman)
            
            # Check collision
            if ghost.x == self.pacman.x and ghost.y == self.pacman.y:
                if not self.game_over:
                    self.game_over = True
                    # Play die sound
                    if not self.die_sound_played:
                        self.sound_manager.play_die()
                        self.die_sound_played = True
    
    def draw(self):
        self.screen.fill(BLACK)
        
        # Draw maze
        for y, row in enumerate(self.maze):
            for x, cell in enumerate(row):
                if cell == 1:
                    pygame.draw.rect(self.screen, BLUE, 
                                   (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE))
                elif cell == 2:
                    center_x = x * CELL_SIZE + CELL_SIZE // 2
                    center_y = y * CELL_SIZE + CELL_SIZE // 2
                    pygame.draw.circle(self.screen, WHITE, (center_x, center_y), 3)
        
        # Draw ghosts
        for ghost in self.ghosts:
            ghost.draw(self.screen)
        
        # Draw PacMan
        self.pacman.draw(self.screen)
        
        # Draw score
        font = pygame.font.Font(None, 36)
        score_text = font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, SCREEN_HEIGHT - 40))
        
        # Draw developer name
        font_small = pygame.font.Font(None, 24)
        name_text = font_small.render("Developer: Navide Arshadi", True, WHITE)
        self.screen.blit(name_text, (SCREEN_WIDTH - 250, SCREEN_HEIGHT - 30))
        
        # Draw controls hint
        controls_text = font_small.render("ESC: Menu | M: Mute", True, LIGHT_GRAY)
        self.screen.blit(controls_text, (10, 10))
        
        # Draw game over or win message
        if self.game_over:
            font_large = pygame.font.Font(None, 72)
            game_over_text = font_large.render("GAME OVER!", True, RED)
            text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            self.screen.blit(game_over_text, text_rect)
            
            restart_text = font.render("Press SPACE to restart or ESC for menu", True, WHITE)
            restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
            self.screen.blit(restart_text, restart_rect)
        
        if self.won:
            font_large = pygame.font.Font(None, 72)
            win_text = font_large.render("YOU WIN!", True, YELLOW)
            text_rect = win_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            self.screen.blit(win_text, text_rect)
            
            restart_text = font.render("Press SPACE to restart or ESC for menu", True, WHITE)
            restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
            self.screen.blit(restart_text, restart_rect)
        
        pygame.display.flip()
    
    def run(self):
        """Run game loop"""
        while True:
            state = self.handle_events()
            if state == "quit":
                return "quit"
            elif state == "restart":
                return "restart"
            elif state == "menu":
                return "menu"
            
            self.update()
            self.draw()
            self.clock.tick(FPS)


def main():
    """Main game loop with menu"""
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Pac-Man with AI Ghosts")
    clock = pygame.time.Clock()
    
    # Initialize sound manager
    sound_manager = SoundManager()
    
    # Game state
    current_state = "menu"
    menu = None
    game = None
    
    running = True
    while running:
        if current_state == "menu":
            if menu is None:
                menu = Menu(screen, sound_manager)
            
            result = menu.handle_events()
            if result == "quit":
                running = False
            elif result == "start_game":
                current_state = "playing"
                game = Game(sound_manager)
                menu = None
            else:
                menu.draw()
                clock.tick(60)
        
        elif current_state == "playing":
            if game is None:
                game = Game(sound_manager)
            
            result = game.run()
            if result == "quit":
                running = False
            elif result == "menu":
                current_state = "menu"
                game = None
            elif result == "restart":
                game = Game(sound_manager)
    
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()