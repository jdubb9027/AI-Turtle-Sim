import turtle
import math


class Raycasting(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.color("white")
        self.speed(0)

        self.list_of_rays = []

    def add_ray(self, num_rays):
        for i in range(num_rays):
            self.list_of_rays.append(Ray())

    def update_ray(self, ray_index, start_x, start_y, angle, length):
        ray = self.list_of_rays[ray_index]

        ray.start_x = start_x
        ray.start_y = start_y
        ray.angle = angle
        ray.length = length

    def draw_ray(self, ray_index):
        ray = self.list_of_rays[ray_index]

        self.goto(ray.start_x, ray.start_y)
        self.setheading(ray.angle)
        self.pendown()

        if ray.detected_object is not None:
            self.fd(ray.detected_distance)
        else:
            self.fd(ray.length)

        self.penup()

    def clear_ray(self):
        self.clear()

    def all_rays_states(self):
        value_list = []

        for ray in self.list_of_rays:
           value_list.append(ray.ray_states())

        return value_list

    def print_rays(self):
        for ray in self.list_of_rays:
            print(ray.ray_states())

    def detect(self, ray_index, world, owner=None):
        ray = self.list_of_rays[ray_index]

        detected_obj, distance = world.raycast(
            ray.start_x,
            ray.start_y,
            ray.angle,
            ray.length,
            ignore=owner
        )

        ray.detected_object = detected_obj
        ray.detected_distance = distance
        ray.normalize_ray()

        return detected_obj

    def sensor_inputs(self, owner):
        """Flat list of numbers for a brain: food closeness per ray, then
        creature closeness per ray. 0 = nothing seen, near 1 = very close."""
        food = []
        mates = []
        enemies = []

        for ray in self.list_of_rays:
            food_value = 0
            mate_value = 0
            enemy_value = 0

            if ray.detected_object is not None:
                if ray.detected_object.object_type == "food":
                    food_value = ray.normalized_distance
                elif ray.detected_object.object_type == "turtle":
                    if ray.detected_object.obj.turtle.color() == owner.obj.turtle.color():
                        mate_value = ray.normalized_distance
                    else:
                        enemy_value = ray.normalized_distance


            food.append(food_value)
            mates.append(mate_value)
            enemies.append(enemy_value)

        return food + mates + enemies

    def sensor_values(self, owner):
        values = []

        for ray in self.list_of_rays:
            if ray.detected_object is None:
                values.append({
                    "type": None,
                    "distance": 0
                })
            else:
                values.append({
                    "type": ray.detected_object.object_type,
                    "distance": ray.normalized_distance
                })

        return values

    def detection_strength(self, object_type, start_ray, end_ray):
        strength = 0

        for ray in self.list_of_rays[start_ray:end_ray]:
            if ray.detected_object is not None:
                if ray.detected_object.object_type == object_type:
                    if ray.normalized_distance > strength:
                        strength += ray.normalized_distance

        return strength

class Ray:
    def __init__(self):
        self.start_x = 0
        self.start_y = 0
        self.angle = 0
        self.length = 0

        self.detected_distance = 0
        self.detected_angle = 0
        self.detected_object = None
        self.normalized_distance = 0

    def ray_states(self):
        return [
            self.start_x,
            self.start_y,
            self.angle,
            self.length,
            self.detected_distance,
            self.detected_angle,
            self.detected_object,
            self.normalized_distance            
        ]

    def normalize_ray(self):
        self.normalized_distance = (1 - (self.detected_distance / self.length))

        return self.normalized_distance
