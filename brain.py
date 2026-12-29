import random
import math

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
OUTPUT_NEURONS = ["turn", "speed"]

def num_inputs(num_rays):
    """How many numbers a brain receives for a creature with num_rays rays."""
    return 3 * num_rays + 1

def sigmoid(x):
    return 1 / (1 + math.exp(-x))

class Brain:
    def think(self, inputs):
        raise NotImplementedError

    def copy(self):
        raise NotImplementedError

class NeuralBrain(Brain):
    def __init__(self, num_of_rays):
        self.num_of_rays = num_of_rays
        self.last_inputs = []
        self.num_inputs = num_inputs(self.num_of_rays)
        self.neuron_weights = {
            "turn": [],
            "speed": []
        }

        self.bias = {
            "turn": random.uniform(-1, 1),
            "speed": random.uniform(-1, 1)
        }

        for _ in range(self.num_inputs):
            self.neuron_weights["turn"].append(random.uniform(-1, 1))
            self.neuron_weights["speed"].append(random.uniform(-1, 1))


    def compute_neuron(self, input_list, weight_list, bias):
        # Multiply each input by its weight   (your zip comprehension)
        results = [neuron_input * weight for neuron_input, weight in zip(input_list, weight_list)]

        # Add them all up                      (sum)
        sum_of_results = sum(results)

        # Add the bias ONCE
        sum_of_results += bias

        # Return the total
        return sum_of_results
    
    def think(self, inputs):
        self.last_inputs = inputs
        turn_total = self.compute_neuron(inputs, self.neuron_weights["turn"], self.bias["turn"])
        speed_total = self.compute_neuron(inputs, self.neuron_weights["speed"], self.bias["speed"])

        return (math.tanh(turn_total), sigmoid(speed_total))

    def mutate(self):
        for neuron in OUTPUT_NEURONS:
            weights = self.neuron_weights[neuron]
            bias = self.bias[neuron]

            for i in range(len(weights)):
                if random.random() < 0.1:
                    weights[i] = weights[i] + random.gauss(0, 0.2)
            
            if random.random() < 0.1:
                bias = bias + random.gauss(0, 0.2)
                self.bias[neuron] = bias


    def copy(self):
        # 1. Make a new brain. (It gets random weights for now; we'll overwrite them.)
        baby = NeuralBrain(self.num_of_rays)

        # 2. Give the baby its OWN copies of the parent's weight lists.
        baby.neuron_weights = {
            "turn":  self.neuron_weights["turn"].copy(),
            "speed": self.neuron_weights["speed"].copy()
        }

        baby.bias = {
            "turn":  self.bias["turn"],
            "speed": self.bias["speed"]
        }

        # 3. Mutate the baby a little.
        baby.mutate()

        return baby

    def contributions(self, neuron):
        # one number per input: input * weight
        results = [neuron_input * weight for neuron_input, weight in zip(self.last_inputs, self.neuron_weights[neuron])]

        return results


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

