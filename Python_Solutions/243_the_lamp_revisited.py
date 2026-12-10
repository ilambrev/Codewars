class Lamp:
    def __init__(self, color):
        self.color = color
        self.on = False

    def toggle_switch(self):
        self.on = not self.on

    def state(self):
        return f"The lamp is {'on' if self.on else 'off'}."


# my_lamp = Lamp("Blue")

# print(my_lamp.color)
# print(my_lamp.on)
# print(my_lamp.state())

# my_lamp.toggle_switch()

# print(my_lamp.state())
