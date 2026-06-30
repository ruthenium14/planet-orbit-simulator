import pygame
import math

pygame.init()

WIDTH, HEIGHT = 800, 800
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Planet Simulation")

WHITE = (255, 255, 255)


class Planet:
    AU = 149.6e6 * 1000
    G = 6.67428e-11
    SCALE = 250 / AU
    TIMESTEP = 3600 * 24

    def __init__(self, x, y, radius, color, mass):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color
        self.mass = mass

        self.orbit = []
        self.sun = False
        self.distance_to_sun = 0

        self.x_vel = 0
        self.y_vel = 0

    def draw(self, win):
        draw_x = self.x * self.SCALE + WIDTH / 2
        draw_y = self.y * self.SCALE + HEIGHT / 2

        # draw orbit trail
        if len(self.orbit) > 2:
            updated_points = []

            for point in self.orbit:
                orbit_x = point[0] * self.SCALE + WIDTH / 2
                orbit_y = point[1] * self.SCALE + HEIGHT / 2
                updated_points.append((orbit_x, orbit_y))

            pygame.draw.lines(win, self.color, False, updated_points, 2)

        # draw planet
        pygame.draw.circle(
            win,
            self.color,
            (int(draw_x), int(draw_y)),
            self.radius
        )

        # optional distance text (only if not sun)
        if not self.sun:
            font = pygame.font.SysFont("comicsans", 14)
            text = font.render(f"{round(self.distance_to_sun/1000, 1)} km", True, WHITE)
            win.blit(
                text,
                (draw_x - text.get_width() / 2, draw_y - text.get_height() / 2)
            )

    def attraction(self, other):
        other_x, other_y = other.x, other.y
        dx = other_x - self.x
        dy = other_y - self.y

        distance = math.sqrt(dx**2 + dy**2)

        if other.sun:
            self.distance_to_sun = distance

        force = self.G * self.mass * other.mass / (distance**2)

        angle = math.atan2(dy, dx)

        fx = math.cos(angle) * force
        fy = math.sin(angle) * force

        return fx, fy

    def update_position(self, planets):
        total_fx = total_fy = 0

        for planet in planets:
            if self == planet:
                continue

            fx, fy = self.attraction(planet)
            total_fx += fx
            total_fy += fy

        self.x_vel += (total_fx / self.mass) * self.TIMESTEP
        self.y_vel += (total_fy / self.mass) * self.TIMESTEP

        self.x += self.x_vel * self.TIMESTEP
        self.y += self.y_vel * self.TIMESTEP

        self.orbit.append((self.x, self.y))


def main():
    run = True
    clock = pygame.time.Clock()

    sun = Planet(0, 0, 30, (255, 255, 0), 1.98892 * 10**30)
    sun.sun = True

    earth = Planet(-1 * Planet.AU, 0, 16, (100, 149, 237), 5.9742 * 10**24)
    earth.y_vel = 29.783 * 1000

    mars = Planet(-1.524 * Planet.AU, 0, 12, (188, 39, 50), 6.39 * 10**23)
    mars.y_vel = 24.077 * 1000

    mercury = Planet(0.387 * Planet.AU, 0, 8, (80, 78, 81), 3.30 * 10**23)
    mercury.y_vel = -47.4 * 1000

    venus = Planet(0.723 * Planet.AU, 0, 14, (255, 255, 255), 4.8685 * 10**24)
    venus.y_vel = -35.02 * 1000

    planets = [sun, earth, mars, mercury, venus]

    while run:
        clock.tick(60)
        WIN.fill((0, 0, 0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        for planet in planets:
            planet.update_position(planets)
            planet.draw(WIN)

        pygame.display.update()

    pygame.quit()


main()