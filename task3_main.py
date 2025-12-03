from display import Display
from assistant import Assistant

a = Assistant("Alex")

d1 = Display(1920, 1080, 92, "Monitor1")
d2 = Display(2560, 1440, 110, "Monitor2")
d3 = Display(3840, 2160, 160, "Monitor3")

a.assign_display(d1)
a.assign_display(d2)
a.assign_display(d3)

a.assist()

a.buy_display(d2)

a.assist()
