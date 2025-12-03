from display import Display

monitor1 = Display(1920, 1080, 92, "OfficeMonitor")
monitor2 = Display(2560, 1440, 110, "GamingMonitor")
monitor3 = Display(3840, 2160, 160, "4KMonitor")

monitor1.compare_with_monitor(monitor2)
monitor2.compare_with_monitor(monitor3)
monitor1.compare_with_monitor(monitor3)
