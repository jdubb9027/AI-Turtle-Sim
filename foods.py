import turtle


max_food = 30
class Food:
    def __init__(self, food_x, food_y, energy=35):
        self.turtle = turtle.Turtle()
        self.turtle.color("yellow")
        self.turtle.shape("circle")
        self.turtle.turtlesize(0.3)
        self.turtle.penup()
        self.food_x = food_x
        self.food_y = food_y
        self.turtle.goto(self.food_x, self.food_y)
        self.energy = energy

    def position(self):
        return self.turtle.position()

    def generate_food(self, food_x, food_y, world_sim, world):

        food = Food(food_x, food_y)
        food_obj = world.WorldObject(
            food,
            "food",
            3
        )

        world_sim.add_object(food_obj)