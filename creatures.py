import math
import random
import turtle
import rays
import time
from brain import HardCodedBrain, NeuralBrain

MAX_TURN = 5     # degrees per frame at full turn output
MAX_SPEED = 3    # distance per frame at full speed output


class Creature:
    def __init__(self, color, x, y, name, num_rays, energy=100, health=100, world=None, brain=None):
        self.turtle = turtle.Turtle()
        self.turtle.color(color)
        self.turtle.shape("turtle")
        self.turtle.penup()
        self.turtle.goto(x, y)
        self.sex = random.choice(["male", "female"])

        self.name = name
        self.energy = energy
        self.health = health
        self.isAlive = True
        self.world = world
        self.attack_dmg = 10
        self.last_attacked = 0

        self.ray = rays.Raycasting()
        self.num_rays = num_rays

        self.ray.add_ray(num_rays)

        self.brain = brain if brain is not None else NeuralBrain(num_rays)

    def get_heading(self):
        return self.turtle.heading()

    def get_xcor(self):
        return self.turtle.xcor()

    def get_ycor(self):
        return self.turtle.ycor()

    def distance_to(self, other):
        return math.dist(self.position(), other.position())

    def position(self):
        return self.turtle.position()

    def get_inputs(self, owner):
        return self.ray.sensor_inputs(owner) + [self.energy / 100]

    def act(self, turn, speed):
        turn = max(-1, min(1, turn))
        speed = max(0, min(1, speed))

        if turn > 0:
            self.turn_left(turn * MAX_TURN)
        elif turn < 0:
            self.turn_right(-turn * MAX_TURN)

        if speed > 0:
            self.move_forward(speed * MAX_SPEED)

    def attack(self, target):
        if self.distance_to(target) < 15:
            current_time = time.time()
            if current_time - self.last_attacked >= 0.5:
                self.last_attacked = current_time
                target.decrease_health(self.attack_dmg)


    def move_forward(self, distance):
        self.turtle.fd(distance)
        self.decrease_energy(distance * .05)

    def turn_left(self, angle):
        self.turtle.left(angle)
        self.decrease_energy(angle * 0.005)

    def turn_right(self, angle):
        self.turtle.right(angle)
        self.decrease_energy(angle * 0.005)

    def print_energy(self):
        print(self.energy)

    def decrease_health(self, amount):
        self.health -= amount

        if self.health <= 0:
            self.health = 0
            self.die()

    def decrease_energy(self, amount):
        self.energy -= amount

        if self.energy <= 0:
            self.energy = 0
            self.die()

    def increase_energy(self, amount):
        self.energy += amount

    def eat(self, food_energy):
        missing_energy = 100 - self.energy
        self.energy = min(self.energy + food_energy, 100)

        

        if missing_energy >= food_energy:
            return

        if self.health < 100:
            food_energy -= missing_energy
            self.energy = 100
            self.health = min(self.health + food_energy/2, 100)

        # Calculate how much energy the creature is missing.
        # Determine whether the food is enough to fill that missing energy.
        # If there's food left over, convert half of that leftover into health.
        # Don't let health exceed 100.

    def die(self):
        if not self.isAlive:
            return

        self.isAlive = False
        self.turtle.hideturtle()

    def keep_on_screen(self):
        x = self.get_xcor()
        y = self.get_ycor()

        if x > 390:
            self.turtle.setx(-390)

        elif x < -390:
            self.turtle.setx(390)

        if y > 290:
            self.turtle.sety(-290)

        elif y < -290:
            self.turtle.sety(290)

    def reproduce(self, energy=50):
        if self.world is None or self.energy < energy:
            return None

        # spawn just behind the parent so the two don't overlap
        heading = self.get_heading()
        back = math.radians(heading + 180)
        spawn_x = self.get_xcor() + math.cos(back) * 12
        spawn_y = self.get_ycor() + math.sin(back) * 12

        baby = Creature(
            color=self.turtle.color()[0],
            x=spawn_x,
            y=spawn_y,
            name="baby",
            num_rays=self.num_rays,
            energy=energy,
            world=self.world,
            brain=self.brain.copy()
        )
        baby.turtle.setheading(heading)

        self.energy -= energy

        self.world.add_creature(baby, "turtle")

        return baby
