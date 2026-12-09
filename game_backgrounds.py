
import pygame
import math
import random
import sys

pygame.init()

WIDTH, HEIGHT = 960, 540
FPS = 60

BLACK = (5, 5, 12)
WHITE = (230, 230, 230)

LEVELS = [
    "HAUNTED MANSION",
    "ABANDONED MUSEUM",
    "MIDNIGHT TRAIN",
    "CORPORATE OFFICE",
    "UNDERGROUND LAB",
    "ANCIENT TEMPLE",
    "DARK FOREST",
    "ABANDONED HOSPITAL",
    "SECRET PRISON",
    "UNDERGROUND BUNKER"
]


class GameBackgrounds:

    def __init__(self, width=WIDTH, height=HEIGHT):

        self.width = width
        self.height = height

        self.screen = pygame.Surface(
            (width, height)
        )

        self.current_level = 1
        self.previous_level = 1
        self.transition = 1.0

        self.particles = []

        for _ in range(90):
            self.particles.append({
                "x": random.randint(0, width),
                "y": random.randint(0, height),
                "speed": random.uniform(8, 35),
                "size": random.randint(1, 3)
            })

        self.font = pygame.font.SysFont(
            "arial", 22, bold=True
        )

        self.small_font = pygame.font.SysFont(
            "arial", 15
        )

    # COMMON DRAWING FUNCTIONS

    def rect(self, color, x, y, w, h):

        pygame.draw.rect(
            self.screen,
            color,
            (int(x), int(y), int(w), int(h))
        )

    def line(self, color, p1, p2, width=1):

        pygame.draw.line(
            self.screen, color,
            p1, p2, width
        )

    def circle(self, color, x, y, radius):

        pygame.draw.circle(
            self.screen, color,
            (int(x), int(y)), int(radius)
        )

    def text(self, message, x, y, color=WHITE):

        image = self.font.render(
            message, True, color
        )

        self.screen.blit(image, (x, y))

    def gradient(self, top, bottom):

        for y in range(self.height):

            ratio = y / self.height

            color = (
                int(top[0]*(1-ratio)+bottom[0]*ratio),
                int(top[1]*(1-ratio)+bottom[1]*ratio),
                int(top[2]*(1-ratio)+bottom[2]*ratio)
            )

            pygame.draw.line(
                self.screen, color,
                (0, y), (self.width, y)
            )

    def draw_floor(self, color, y=410):

        self.rect(
            color, 0, y,
            self.width, self.height-y
        )

        for i in range(0, self.width, 80):

            self.line(
                (35, 35, 42),
                (i, y),
                (i-40, self.height)
            )

        for i in range(y+40, self.height, 40):

            self.line(
                (35, 35, 42),
                (0, i),
                (self.width, i)
            )

    def glow(self, x, y, radius, color):

        layer = pygame.Surface(
            (self.width, self.height),
            pygame.SRCALPHA
        )

        for r in range(radius, 0, -12):

            alpha = int(
                3 + 18*(1-r/radius)
            )

            pygame.draw.circle(
                layer,
                (*color, alpha),
                (int(x), int(y)),
                r
            )

        self.screen.blit(layer, (0, 0))

    # ENVIRONMENT 1
    # HAUNTED MANSION

    def haunted_mansion(self, t):

        self.gradient(
            (12, 9, 20),
            (35, 20, 25)
        )

        self.rect(
            (38, 28, 37),
            0, 0, 960, 420
        )

        # Wall panels

        for x in range(30, 960, 180):

            pygame.draw.rect(
                self.screen,
                (65, 42, 48),
                (x, 30, 140, 350),
                4
            )

        # Broken windows

        for x in (130, 700):

            self.rect(
                (5, 8, 20),
                x, 70, 110, 180
            )

            self.line(
                (90, 80, 90),
                (x, 70), (x+110, 250), 3
            )

            self.line(
                (90, 80, 90),
                (x+110, 70), (x, 250), 3
            )

        # Main door

        pygame.draw.rect(
            self.screen,
            (24, 12, 18),
            (390, 110, 170, 300)
        )

        pygame.draw.rect(
            self.screen,
            (105, 68, 45),
            (390, 110, 170, 300), 5
        )

        self.circle(
            (180, 120, 50),
            535, 260, 6
        )

        # Candles

        for x in (70, 300, 650, 870):

            self.rect(
                (100, 80, 65),
                x, 340, 12, 50
            )

            flicker = math.sin(t*8+x)*3

            self.glow(
                x+6, 335, 65,
                (255, 120, 30)
            )

            self.circle(
                (255, 180, 60),
                x+6, 330+flicker, 5
            )

        # Cobwebs

        for x in (0, 820):

            for i in range(5):

                self.line(
                    (90, 85, 90),
                    (x, 0),
                    (x+100, i*22)
                )

        self.draw_floor(
            (28, 19, 24)
        )

    # ENVIRONMENT 2
    # ABANDONED MUSEUM

    def abandoned_museum(self, t):

        self.gradient(
            (15, 20, 32),
            (45, 40, 35)
        )

        self.rect(
            (42, 44, 55),
            0, 0, 960, 420
        )

        # Museum pillars

        for x in (70, 300, 650, 870):

            self.rect(
                (95, 90, 78),
                x, 40, 35, 360
            )

            self.rect(
                (125, 115, 95),
                x-10, 35, 55, 18
            )

            self.rect(
                (125, 115, 95),
                x-10, 390, 55, 18
            )

        # Paintings

        paintings = [
            (160, (110, 55, 45)),
            (420, (50, 65, 80)),
            (700, (90, 75, 45))
        ]

        for x, color in paintings:

            pygame.draw.rect(
                self.screen,
                (120, 90, 50),
                (x, 100, 110, 140), 8
            )

            self.rect(
                color,
                x+12, 112, 86, 116
            )

            self.circle(
                (190, 170, 120),
                x+55, 160, 23
            )

        # Display cases

        for x in (120, 390, 660):

            pygame.draw.rect(
                self.screen,
                (100, 140, 155),
                (x, 320, 150, 85), 3
            )

            self.rect(
                (45, 55, 60),
                x, 405, 150, 12
            )

            self.glow(
                x+75, 340, 65,
                (60, 160, 180)
            )

            self.circle(
                (190, 170, 90),
                x+75, 360, 10
            )

        self.draw_floor(
            (28, 30, 36)
        )

    # ENVIRONMENT 3
    # MIDNIGHT TRAIN

    def midnight_train(self, t):

        self.gradient(
            (2, 5, 18),
            (18, 25, 45)
        )

        # Moving night scenery

        for i in range(20):

            x = (
                i*95-int(t*80)
            ) % 1100

            self.rect(
                (12, 20, 35),
                x, 100, 5, 180
            )

        # Train interior

        self.rect(
            (55, 35, 30),
            0, 0, 960, 420
        )

        # Ceiling lights

        for x in range(90, 960, 220):

            self.rect(
                (100, 100, 85),
                x, 30, 100, 15
            )

            self.glow(
                x+50, 50, 100,
                (255, 180, 90)
            )

        # Compartment windows

        for x in (60, 360, 660):

            self.rect(
                (5, 12, 32),
                x, 90, 230, 140
            )

            self.circle(
                (180, 190, 220),
                x+170, 130, 18
            )

            self.line(
                (80, 100, 120),
                (x+115, 90),
                (x+115, 230), 4
            )

            self.rect(
                (110, 80, 60),
                x-8, 80, 246, 12
            )

        # Train seats

        for x in (50, 350, 650):

            self.rect(
                (65, 20, 25),
                x, 270, 210, 130
            )

            self.rect(
                (100, 35, 40),
                x+15, 245, 180, 100
            )

        # Missing briefcase

        self.rect(
            (80, 45, 20),
            440, 360, 70, 45
        )

        self.rect(
            (150, 110, 45),
            460, 350, 30, 10
        )

        self.draw_floor(
            (25, 20, 22), 420
        )

    # ENVIRONMENT 4
    # CORPORATE OFFICE

    def corporate_office(self, t):

        self.gradient(
            (10, 18, 32),
            (25, 30, 40)
        )

        self.rect(
            (35, 45, 58),
            0, 0, 960, 420
        )

        # Glass windows

        for x in range(20, 960, 160):

            self.rect(
                (12, 25, 42),
                x, 35, 130, 270
            )

            self.line(
                (75, 100, 120),
                (x, 35), (x, 305), 3
            )

            self.line(
                (75, 100, 120),
                (x+130, 35), (x+130, 305), 3
            )

            # City lights

            for j in range(5):

                bx = x+10+j*23
                by = 100+(j*31)%150

                self.rect(
                    (180, 140, 70),
                    bx, by, 8, 5
                )

        # Office desks and computers

        for x in (80, 380, 680):

            self.rect(
                (75, 48, 35),
                x, 310, 190, 15
            )

            self.rect(
                (45, 50, 60),
                x+40, 240, 100, 70
            )

            self.rect(
                (10, 15, 22),
                x+55, 210, 75, 65
            )

            self.rect(
                (25, 90, 110),
                x+61, 216, 63, 50
            )

            self.glow(
                x+95, 240, 65,
                (20, 130, 170)
            )

        # Confidential document

        self.rect(
            (190, 180, 145),
            470, 300, 65, 42
        )

        self.text(
            "SECRET",
            472, 310,
            (110, 20, 20)
        )

        self.draw_floor(
            (22, 25, 32), 420
        )

    # ENVIRONMENT 5
    # UNDERGROUND LAB

    def underground_lab(self, t):

        self.gradient(
            (2, 15, 18),
            (8, 30, 32)
        )

        self.rect(
            (20, 42, 43),
            0, 0, 960, 420
        )

        # Wall panels

        for x in range(0, 960, 120):

            pygame.draw.rect(
                self.screen,
                (40, 80, 75),
                (x, 30, 110, 340), 3
            )

        # Pipes

        for y in (80, 110):

            self.line(
                (100, 120, 110),
                (0, y), (960, y), 8
            )

        # Experiment chambers

        for x in (100, 380, 660):

            self.glow(
                x+65, 250, 100,
                (20, 255, 120)
            )

            pygame.draw.rect(
                self.screen,
                (100, 180, 155),
                (x, 120, 130, 230), 5
            )

            self.rect(
                (10, 90, 65),
                x+8, 128, 114, 210
            )

            bubble_y = (
                240 + math.sin(t*2+x)*35
            )

            self.circle(
                (80, 255, 170),
                x+65, bubble_y, 13
            )

            self.circle(
                (30, 150, 100),
                x+30, bubble_y+35, 7
            )

        # Warning lights

        for x in (30, 920):

            blink = int(
                (math.sin(t*5)+1)*100
            )

            self.circle(
                (255, blink, 0),
                x, 55, 12
            )

        self.draw_floor(
            (10, 25, 25), 420
        )

    # ENVIRONMENT 6
    # ANCIENT TEMPLE

    def ancient_temple(self, t):

        self.gradient(
            (20, 15, 10),
            (50, 32, 15)
        )

        self.rect(
            (65, 48, 30),
            0, 0, 960, 420
        )

        # Ancient pillars

        for x in (60, 240, 700, 880):

            self.rect(
                (110, 85, 52),
                x, 45, 65, 360
            )

            self.rect(
                (140, 105, 65),
                x-12, 40, 90, 22
            )

            self.rect(
                (140, 105, 65),
                x-12, 390, 90, 22
            )

            for y in range(90, 360, 55):

                self.line(
                    (75, 55, 35),
                    (x+12, y),
                    (x+50, y+25), 3
                )

        # Temple entrance

        pygame.draw.rect(
            self.screen,
            (20, 12, 8),
            (360, 80, 240, 330)
        )

        pygame.draw.rect(
            self.screen,
            (140, 100, 50),
            (360, 80, 240, 330), 10
        )

        # Ancient symbols

        for x in (410, 480, 550):

            self.circle(
                (200, 150, 60),
                x, 180, 18
            )

            self.circle(
                (65, 40, 20),
                x, 180, 11
            )

        # Torches

        for x in (170, 790):

            self.glow(
                x, 260, 110,
                (255, 120, 20)
            )

            flicker = math.sin(t*9+x)*4

            self.circle(
                (255, 150, 30),
                x, 250+flicker, 12
            )

        self.draw_floor(
            (40, 30, 20)
        )

    # ENVIRONMENT 7
    # DARK FOREST

    def dark_forest(self, t):

        self.gradient(
            (3, 8, 18),
            (10, 25, 20)
        )

        # Moon

        self.glow(
            750, 100, 140,
            (100, 130, 180)
        )

        self.circle(
            (170, 185, 200),
            750, 100, 42
        )

        # Distant trees

        for i in range(18):

            x = i*65-20
            h = 180+(i*47)%150

            self.rect(
                (20, 28, 23),
                x, 270-h/2, 12, h
            )

            pygame.draw.polygon(
                self.screen,
                (10, 30, 22),
                [
                    (x-65, 280-h/2),
                    (x+6, 110-h/2),
                    (x+80, 280-h/2)
                ]
            )

        # Foreground trees

        for x in (20, 150, 800, 930):

            self.rect(
                (35, 22, 16),
                x, 140, 35, 350
            )

            for j in range(3):

                pygame.draw.polygon(
                    self.screen,
                    (5, 22, 14),
                    [
                        (x-90+j*10, 250-j*60),
                        (x+15, 50-j*55),
                        (x+110, 250-j*60)
                    ]
                )

        # Fireflies

        for i in range(15):

            x = (
                i*73+math.sin(t*2+i)*20
            ) % 960

            y = 220+math.sin(t*3+i)*100

            self.glow(
                x, y, 25,
                (100, 255, 100)
            )

            self.circle(
                (150, 255, 120),
                x, y, 3
            )

        self.draw_floor(
            (8, 20, 12), 420
        )

    # ENVIRONMENT 8
    # ABANDONED HOSPITAL

    def abandoned_hospital(self, t):

        self.gradient(
            (22, 30, 34),
            (38, 40, 42)
        )

        self.rect(
            (65, 72, 72),
            0, 0, 960, 420
        )

        # Wall tiles

        for x in range(0, 960, 120):

            self.line(
                (90, 95, 95),
                (x, 0), (x, 420), 2
            )

        # Hospital beds

        for x in (100, 400, 700):

            self.rect(
                (100, 105, 100),
                x, 330, 190, 12
            )

            self.rect(
                (150, 150, 140),
                x+20, 275, 100, 55
            )

            self.rect(
                (210, 210, 195),
                x+30, 265, 80, 40
            )

            self.circle(
                (15, 15, 15),
                x+30, 350, 8
            )

            self.circle(
                (15, 15, 15),
                x+160, 350, 8
            )

        # Flickering lights

        for x in (200, 480, 760):

            brightness = int(
                100+math.sin(t*7+x)*40
            )

            self.rect(
                (brightness, brightness, brightness),
                x, 35, 110, 12
            )

            self.glow(
                x+55, 50, 75,
                (170, 200, 180)
            )

        # Medical cross

        self.rect(
            (120, 30, 35),
            450, 110, 55, 55
        )

        self.rect(
            (220, 220, 210),
            472, 118, 12, 40
        )

        self.rect(
            (220, 220, 210),
            458, 132, 40, 12
        )

        self.draw_floor(
            (30, 35, 35), 420
        )

    # ENVIRONMENT 9
    # SECRET PRISON

    def secret_prison(self, t):

        self.gradient(
            (10, 12, 16),
            (30, 32, 35)
        )

        self.rect(
            (42, 45, 50),
            0, 0, 960, 420
        )

        # Prison cells

        for x in (50, 350, 650):

            self.rect(
                (15, 18, 22),
                x, 80, 240, 320
            )

            # Metal bars

            for bx in range(x, x+241, 30):

                self.line(
                    (130, 140, 145),
                    (bx, 80),
                    (bx, 400), 5
                )

            self.line(
                (130, 140, 145),
                (x, 80), (x+240, 80), 5
            )

            self.line(
                (130, 140, 145),
                (x, 400), (x+240, 400), 5
            )

            self.glow(
                x+120, 130, 70,
                (100, 110, 120)
            )

        # Warning lights

        for x in (120, 480, 840):

            blink = int(
                80+math.sin(t*5+x)*100
            )

            self.circle(
                (blink, 15, 15),
                x, 45, 12
            )

        # Security door

        self.rect(
            (70, 75, 80),
            420, 180, 120, 220
        )

        pygame.draw.rect(
            self.screen,
            (150, 150, 150),
            (420, 180, 120, 220), 4
        )

        self.rect(
            (25, 25, 30),
            450, 220, 60, 20
        )

        self.draw_floor(
            (20, 22, 26), 420
        )

    # ENVIRONMENT 10
    # UNDERGROUND BUNKER

    def underground_bunker(self, t):

        self.gradient(
            (10, 18, 25),
            (25, 30, 35)
        )

        self.rect(
            (40, 50, 60),
            0, 0, 960, 420
        )

        # Concrete wall sections

        for x in range(0, 960, 160):

            pygame.draw.rect(
                self.screen,
                (65, 75, 80),
                (x, 40, 150, 330), 3
            )

        # Control panels

        for x in (90, 390, 690):

            self.rect(
                (20, 30, 38),
                x, 120, 180, 170
            )

            for j in range(3):

                self.rect(
                    (50, 65, 70),
                    x+15, 140+j*38, 145, 25
                )

                blink = int(
                    120+math.sin(t*5+j+x)*100
                )

                self.circle(
                    (0, blink, 80),
                    x+30, 152+j*38, 5
                )

            # Screens

            self.rect(
                (5, 20, 25),
                x+45, 75, 90, 35
            )

            self.glow(
                x+90, 90, 60,
                (0, 120, 160)
            )

        # Heavy bunker door

        pygame.draw.rect(
            self.screen,
            (85, 95, 100),
            (390, 320, 180, 100)
        )

        pygame.draw.rect(
            self.screen,
            (140, 150, 150),
            (390, 320, 180, 100), 6
        )

        self.circle(
            (180, 150, 70),
            540, 370, 10
        )

        # Emergency lights

        for x in (30, 930):

            self.glow(
                x, 50, 65,
                (255, 30, 10)
            )

            self.circle(
                (230, 35, 20),
                x, 50, 10
            )

        self.draw_floor(
            (25, 30, 35), 420
        )

    # ATMOSPHERIC PARTICLES

    def update_particles(self, dt):

        for p in self.particles:

            p["y"] -= p["speed"] * dt

            p["x"] += math.sin(
                p["y"] * 0.02
            ) * 12 * dt

            if p["y"] < 0:

                p["y"] = self.height

                p["x"] = random.randint(
                    0, self.width
                )

    def draw_particles(self):

        for p in self.particles:

            self.circle(
                (100, 115, 120),
                p["x"],
                p["y"],
                p["size"]
            )

    # FOG EFFECT

    def draw_fog(self, t):

        fog = pygame.Surface(
            (self.width, self.height),
            pygame.SRCALPHA
        )

        for i in range(5):

            x = (
                math.sin(t*0.15+i)*180
                + i*220
            ) % self.width

            y = (
                400 + math.sin(t*0.3+i)*35
            )

            pygame.draw.ellipse(
                fog,
                (150, 160, 170, 12),
                (x-180, y-40, 360, 100)
            )

        self.screen.blit(fog, (0, 0))

    # LEVEL SWITCHING

    def set_level(self, level_id):

        level_id = max(
            1, min(10, int(level_id))
        )

        if level_id != self.current_level:

            self.previous_level = self.current_level

            self.current_level = level_id

            self.transition = 0.0

    def next_level(self):

        self.set_level(
            self.current_level % 10 + 1
        )

    def previous(self):

        self.set_level(
            (self.current_level - 2) % 10 + 1
        )

    # MAIN ENVIRONMENT DRAW FUNCTION

    def draw_environment(
        self, screen, level_id, animation_time
    ):

        self.set_level(level_id)

        scenes = [
            self.haunted_mansion,
            self.abandoned_museum,
            self.midnight_train,
            self.corporate_office,
            self.underground_lab,
            self.ancient_temple,
            self.dark_forest,
            self.abandoned_hospital,
            self.secret_prison,
            self.underground_bunker
        ]

        scene = scenes[self.current_level-1]

        scene(animation_time)

        self.draw_fog(animation_time)

        self.draw_particles()

        # Horror transition

        if self.transition < 1.0:

            self.transition = min(
                1.0,
                self.transition + 0.025
            )

            fade = pygame.Surface(
                (self.width, self.height)
            )

            fade.fill(BLACK)

            fade.set_alpha(
                int(255*(1-self.transition))
            )

            self.screen.blit(
                fade, (0, 0)
            )

        # Level title

        title = LEVELS[
            self.current_level-1
        ]

        title_image = self.font.render(
            title, True, (220, 200, 170)
        )

        self.screen.blit(
            title_image, (25, 20)
        )

        # Level counter

        counter = self.small_font.render(
            f"LEVEL {self.current_level}/10",
            True, (180, 180, 180)
        )

        self.screen.blit(
            counter, (25, 52)
        )

        screen.blit(
            self.screen, (0, 0)
        )


# ==========================================================
# STANDALONE TEST APPLICATION
# ==========================================================

def main():

    screen = pygame.display.set_mode(
        (WIDTH, HEIGHT)
    )

    pygame.display.set_caption(
        "MYSTERYVERSE - 10 Horror Environments"
    )

    clock = pygame.time.Clock()

    game = GameBackgrounds()

    running = True

    animation_time = 0

    while running:

        dt = min(
            clock.tick(FPS) / 1000.0,
            0.05
        )

        animation_time += dt

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                running = False

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:

                    running = False

                elif event.key == pygame.K_RIGHT:

                    game.next_level()

                elif event.key == pygame.K_LEFT:

                    game.previous()

                elif pygame.K_1 <= event.key <= pygame.K_9:

                    game.set_level(
                        event.key - pygame.K_0
                    )

                elif event.key == pygame.K_0:

                    game.set_level(10)

        game.update_particles(dt)

        game.draw_environment(
            screen,
            game.current_level,
            animation_time
        )

        pygame.display.flip()

    pygame.quit()

    sys.exit()


if __name__ == "__main__":

    main()


