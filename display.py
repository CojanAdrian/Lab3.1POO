class Display:
    def __init__(self, width, height, ppi, model):
        self.width = width
        self.height = height
        self.ppi = ppi
        self.model =model

    def area(self):
        return self.width * self.height

    def compare_size(self, other):
        print("Comparing size:", self.model, "vs", other.model)

        if self.area() > other.area():
            print(self.model, "is BIGGER than", other.model)    
        elif self.area() < other.area():
            print(self.model, "is SMALLER than", other.model)
        else:
            print(self.model, "and", other.model, "have SAME size")  

        print() 

    def compare_sharpness(self, other):
        print("Comparing sharpness:", self.model, "vs", other.model)

        if self.ppi > other.ppi:
            print(self.model, "is SHARPER than", other.model)
        elif self.ppi < other.ppi:
            print(self.model, "is LESS SHARP than", other.model)
        else:
            print(self.model, "and", other.model, "have SAME sharpness")

        print()

    def compare_with_monitor(self, other):
        print("Comparing", self.model, "with", other.model)
        self.compare_size(other)
        self.compare_sharpness(other)
        print("End comparison")
        print()