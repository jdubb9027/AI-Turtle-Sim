import math


class World:
    def __init__(self):
        self.objects = []

    def add_object(self, obj):
        if obj not in self.objects:
            self.objects.append(obj)

    def remove_object(self, obj):
        if obj in self.objects:
            self.objects.remove(obj)

    def print_objects(self):
        for obj in self.objects:
            print(obj.obj_values())

    def get_creatures(self):
        creatures = []

        for obj in self.objects:
            if obj.object_type == "turtle":
                creatures.append(obj)

        return creatures

    def get_food(self):
        food = []

        for obj in self.objects:
            if obj.object_type == "food":
                food.append(obj)

        return food

    def add_creature(self, creature, object_type, radius=5):
        obj = WorldObject(creature, object_type, radius)
        self.add_object(obj)
        return obj

    def object_at(self, x, y, ignore=None):
        for obj in self.objects:
            if obj is ignore:
                continue

            object_x, object_y = obj.position()

            dx = object_x - x
            dy = object_y - y

            if dx * dx + dy * dy <= obj.radius * obj.radius:
                return obj

        return None

    def raycast(self, start_x, start_y, angle, length, ignore=None):
        """Return (nearest_object, distance) along a ray, or (None, length).

        A point on the ray is start + t * direction. Plugging that into the
        circle equation |point - center|^2 = radius^2 gives a quadratic in t.
        Because direction is a unit vector, the t^2 coefficient is 1, so the
        solution is t = -b - sqrt(b^2 - c).
        """
        dir_x = math.cos(math.radians(angle))
        dir_y = math.sin(math.radians(angle))

        closest_obj = None
        closest_dist = length

        for obj in self.objects:
            if obj is ignore:
                continue

            object_x, object_y = obj.position()

            # vector from the circle's center to the ray's start
            fx = start_x - object_x
            fy = start_y - object_y

            b = fx * dir_x + fy * dir_y
            c = fx * fx + fy * fy - obj.radius * obj.radius

            if c <= 0:
                # ray starts inside the circle
                dist = 0
            else:
                if b > 0:
                    continue  # circle is behind the ray

                disc = b * b - c

                if disc < 0:
                    continue  # ray misses the circle

                dist = -b - math.sqrt(disc)

            if dist < closest_dist:
                closest_dist = dist
                closest_obj = obj

        return closest_obj, closest_dist

    def object_touching(self, x, y, radius, object_type=None):
        touching = []

        for obj in self.objects:
            if object_type is not None:
                if obj.object_type != object_type:
                    continue

            object_x, object_y = obj.position()
            dx = object_x - x
            dy = object_y - y

            distance_squared = dx * dx + dy * dy
            combined_radius = radius + obj.radius

            if distance_squared <= combined_radius * combined_radius:
                touching.append(obj)

        return touching


class WorldObject:
    def __init__(self, obj, object_type, radius):
        self.obj = obj
        self.object_type = object_type
        self.radius = radius

    def position(self):
        return self.obj.position()

    def obj_values(self):
        x, y = self.position()
        return [x, y, self.object_type, self.radius]

