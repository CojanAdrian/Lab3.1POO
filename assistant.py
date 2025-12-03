from display import Display

class Assistant:
    def __init__(self, name):
        self.name = name
        self.displays = []

    def assign_display(self, d):
        self.displays.append(d)
        print(self.name, "assigned:", d.model)

    def assist(self):
        if len(self.displays) == 0:
            print(self.name, "has no displays.")
            return

        print(self.name, "is checking displays...")

        best = self.displays[0]

        for d in self.displays:
            if d.area() > best.area():
                best = d
            elif d.area() == best.area() and d.ppi > best.ppi:
                best = d

        print("Best display:", best.model)

    def buy_display(self, d):
        if d in self.displays:
            self.displays.remove(d)
            print(self.name, "bought:", d.model)
        else:
            print("Display not found!")
