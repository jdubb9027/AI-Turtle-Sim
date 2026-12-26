import turtle
import world

MAX_FOOD = 30
class Food:
    def __init__(self, food_x, food_y, plant_color="green", ripe_size=0.3, energy=35, frames_to_ripen=600, ripe=False,):
        self.turtle = turtle.Turtle()
        self.turtle.shape("circle")
        self.ripe_size = ripe_size
        self.turtle.penup()
        self.food_x = food_x
        self.food_y = food_y
        self.turtle.goto(self.food_x, self.food_y)
        self.energy = energy
        self.growth_rate = self.ripe_size / frames_to_ripen
        self.ripe = ripe

        if self.ripe:
            self.plant_size = self.ripe_size
            self.turtle.color(plant_color)
        else:
            self.plant_size = 0.1
            self.turtle.color("yellow")

        self.turtle.turtlesize(self.plant_size)

    def position(self):
        return self.turtle.position()

    def grow(self):
        # If this plant is already ripe, there's nothing to do. Stop here.
        if self.ripe:
            return

        # Grow a little bit.
        self.plant_size = self.plant_size + self.growth_rate

        # Did it just become ripe?
        if self.plant_size >= self.ripe_size:
            self.plant_size = self.ripe_size   # snap to exactly ripe
            self.turtle.color("green")
            self.ripe = True

        # Show the new size on screen.
        self.turtle.turtlesize(self.plant_size)


    @staticmethod
    def generate_food(food_x, food_y, is_ripe, world_sim):

        food = Food(food_x, food_y, ripe=is_ripe)
        food_obj = world.WorldObject(
            food,
            "food",
            3
        )

        world_sim.add_object(food_obj)
