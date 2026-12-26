import turtle
import random
import time
import world
import creatures
import foods
import viewer


### Creates the Screen ###
screen = turtle.Screen()
screen.title("AI Turtles")
screen.bgcolor("black")
screen.setup(width=800, height=600)

screen.tracer(0)

### Init world object ###
world_sim = world.World()

### Num Rays ###
num_rays = 10

### Viewer Init for Brain ###
view = viewer.Viewer(num_rays)

### Draw Ray Control ###
draw_rays_on = False


### Creates Blue turtle team ###
blue_creature = creatures.Creature(
    "blue",
    -100,
    100,
    "blue_turtle",
    num_rays,
    world=world_sim
)

### Creates Red turtle team ###
red_creature = creatures.Creature(
    "red",
    -100,
    -100,
    "red_turtle",
    num_rays,
    world=world_sim
)


### Add turtles to world object ###
world_sim.add_creature(
    blue_creature,
    "turtle",
    5
)

world_sim.add_creature(
    red_creature,
    "turtle",
    5
)


### Food ###
for amount_of_food in range(foods.MAX_FOOD):

    food_x = random.randint(-390, 390)
    food_y = random.randint(-290, 290)

    food = foods.Food.generate_food(food_x, food_y, world_sim=world_sim, is_ripe=True)



### Ray casting settings ###
FOV_angle = 60
rays_length = 100

ray_spacing = FOV_angle / (num_rays - 1)


### Main simulation loop ###
while True:
    # start_time = time.perf_counter()

    ### Controls speed of simulation ###
    time.sleep(1 / 60)


    # Get all creatures currently in the world
    creature_objects = world_sim.get_creatures()


    # Process every creature
    for creature_obj in creature_objects:

        creature = creature_obj.obj


        # Skip dead creatures
        if not creature.isAlive:
            continue


        ### Get creature position ###
        creature_heading = creature.get_heading()
        creature_x = creature.get_xcor()
        creature_y = creature.get_ycor()


        ### Keep creature on screen ###
        creature.keep_on_screen()


        ### Get this creature's raycasting system ###
        ray = creature.ray


        ### Clear previous rays ###
        ray.clear_ray()


        ### Create rays ###
        for single_ray in range(num_rays):

            ray_angle = (
                -(FOV_angle / 2)
                + single_ray * ray_spacing
                + creature_heading
            )


            ray.update_ray(
                single_ray,
                creature_x,
                creature_y,
                ray_angle,
                rays_length
            )


            ### Detect objects ###
            ray.detect(
                single_ray,
                world_sim,
                owner=creature_obj
            )

            ### Draw ray ###
            if draw_rays_on:
                ray.draw_ray(single_ray)


        ################################################################
        # AI / SENSORS
        #
        # sensors -> numbers -> brain -> action. To change how creatures
        # think, swap the brain (see brain.py); this block stays the same.
        ################################################################

        inputs = creature.get_inputs(creature_obj)

        turn, speed = creature.brain.think(inputs)

        creature.act(turn, speed)


        ################################################################
        # REPRODUCTION
        ################################################################

        if creature.energy >= 75:
            ### TEMP CREATURE MAX - KEEP FROM SLOWING SIM DOWN ###
            # if len(world_sim.get_creatures()) < 30:
            creature.reproduce()


        ################################################################
        # FOOD
        ################################################################

        food_objects = world_sim.object_touching(
            creature.get_xcor(),
            creature.get_ycor(),
            15,
            "food"
        )


        for food_obj in food_objects:
            if not food_obj.obj.ripe:
                continue

            creature.eat(
                food_obj.obj.energy
            )

            world_sim.remove_object(food_obj)

            food_obj.obj.turtle.hideturtle()


        ################################################################
        # DEATH
        ################################################################

        if not creature.isAlive:

            world_sim.remove_object(creature_obj)

            creature.ray.clear_ray()

    ################################################################
    # FOOD_GROWTH
    ################################################################
    for food_obj in world_sim.get_food():
        food_obj.obj.grow()

    if len(world_sim.get_food()) < 29:
        food_x = random.randint(-390, 390)
        food_y = random.randint(-290, 290)

        food = foods.Food.generate_food(food_x, food_y,  world_sim=world_sim, is_ripe=False,)

    view.show_thinking(blue_creature.brain)

    # elapsed = time.perf_counter() - start_time

    # print("Frame time:", elapsed)
    # print("FPS:", 1 / elapsed)
    ### Update screen ###
    screen.update()