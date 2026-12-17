"""Brains decide what a creature does each frame.

A brain is any object with two methods:

    think(inputs) -> (turn, speed)
    copy()       -> a new brain (used when a creature reproduces)

inputs : flat list of numbers built by Creature.get_inputs():

         [food_0 ... food_{n-1},
          creature_0 ... creature_{n-1},
          energy]

food_i / creature_i are 0 when ray i sees nothing of that kind
and approach 1 the closer the thing is.

energy is 0..1.

Ray 0 is the rightmost ray.
Ray n-1 is the leftmost ray.

turn:
    -1 = full right
     0 = straight
    +1 = full left

speed:
     0 = stopped
     1 = full speed
"""


def num_inputs(num_rays):
    """How many numbers a brain receives for a creature with num_rays rays."""
    return 3 * num_rays + 1


class Brain:
    def think(self, inputs):
        raise NotImplementedError

    def copy(self):
        raise NotImplementedError


class HardCodedBrain(Brain):
    """Simple food-seeking brain.

    The creature looks at every food ray and steers toward
    the strongest food signal.

    Unlike the old version, the creature continues moving
    while turning.
    """

    def __init__(self, num_rays):
        self.num_rays = num_rays

    def think(self, inputs):
        n = self.num_rays

        # First n inputs are food sensor values.
        food = inputs[:n]
        mates = inputs[n:2*n]
        enemies = inputs[2*n:3*n]

        # ---------------------------------------------------------
        # Find the strongest food signal
        # ---------------------------------------------------------

        strongest_food = max(food)

        # ---------------------------------------------------------
        # Find the strongest mate signal
        # ---------------------------------------------------------

        strongest_mate = max(mates)

        # ---------------------------------------------------------
        # Find the strongest enemy signal
        # ---------------------------------------------------------

        strongest_enemy = max(enemies)

        if strongest_enemy > 0:
            target_ray = enemies.index(strongest_enemy)

            if n == 1:
                turn = 0
            else:
                turn = (target_ray / (n - 1)) * 2 - 1
                turn = -turn

            turn_amount = abs(turn)

            speed = 1 - (turn_amount * 0.5)

            # Make sure speed never drops below 0.5.
            speed = max(0.5, speed)

            return turn, speed

        # No food is visible.
        # Just continue moving straight.
        if strongest_food > 0:
            # Find which ray sees the strongest food.
            target_ray = food.index(strongest_food)

            if n == 1:
                turn = 0
            else:
                turn = (target_ray / (n - 1)) * 2 - 1

            turn_amount = abs(turn)

            speed = 1 - (turn_amount * 0.5)

            # Make sure speed never drops below 0.5.
            speed = max(0.5, speed)

            return turn, speed

        if strongest_mate > 0:
            target_ray = mates.index(strongest_mate)

            if n == 1:
                turn = 0
            else:
                turn = (target_ray / (n - 1)) * 2 - 1

            turn_amount = abs(turn)

            speed = 1 - (turn_amount * 0.5)

            # Make sure speed never drops below 0.5.
            speed = max(0.5, speed)

            return turn, speed

        return 0, 1


    def copy(self):
        return HardCodedBrain(self.num_rays)

