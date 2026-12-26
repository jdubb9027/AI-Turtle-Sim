import tkinter as Tk
from tkinter import ttk
import brain



class Viewer:
    def __init__(self, num_rays):
        self.top = Tk.Toplevel()
        self.num_inputs = brain.num_inputs(num_rays)
        self.canvas = Tk.Canvas(self.top, width=700, height=1000, bg="black")
        self.top.title("Brain Viewer for turtle")
        self.top.geometry("700x1000")
        self.in_oval_ids = []
        self.out_oval_ids = []
        self.line_weight_ids = []
        self.x_axis = 20
        self.y_axis = 20
        self.rad = 10
        self.spacing = 28

        for i in range(self.num_inputs):
            offset = i * self.spacing

            in_oval = self.canvas.create_oval((self.x_axis - self.rad), ((self.y_axis + offset) - self.rad), (self.x_axis + self.rad),
                                               ((self.y_axis + offset) + self.rad), fill="light gray")

            self.in_oval_ids.append(in_oval)

        for j, neuron in enumerate(brain.OUTPUT_NEURONS):
            offset = j * (self.spacing * 10)

            out_oval = self.canvas.create_oval((680 - self.x_axis) - self.rad * 2, ((1000/2 - 200) + offset) - self.rad * 2, (680 - self.x_axis) + self.rad * 2,
                                                ((1000/2 - 200) +  offset) + self.rad * 2, fill="light gray")

            self.out_oval_ids.append(out_oval)

        print(self.in_oval_ids)
        self.canvas.pack()

    def show_thinking(self, turtle_brain):
        for single_input in range(self.num_inputs):
            if turtle_brain.last_inputs[single_input]:
                self.canvas.itemconfig(self.in_oval_ids[single_input], fill="white")
            else:
                self.canvas.itemconfig(self.in_oval_ids[single_input], fill="gray")

