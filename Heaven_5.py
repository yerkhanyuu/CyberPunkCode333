from Base import *
def run_5():
    """Заезд №5"""
    print_battery()
    set_heading(0)

    righta(100, 400)
    go(100, 30, 40, 30, 0, 1)
    turn(90, 45)
    go(235, 15, 60, 37, 100, 1)
    turn(90, 45)
    go(760, 15, 80, 37, 260, 1)
    turn(90, -90)
    go(340, 15, 80, 37, 120, 1)
    turn(90, 45, pivot=RIGHT)
    go(150, 15, 50, 37, 100, 1)
    go(130, 35, 35, 35, 0, 1)
    go(-70, 40, 60, 40, 0, 1)
    turn(90, 90)
    go(500, 15, 80, 37, 0, 1)
    turn(90, 45)
    go(380, 15, 80, 37, 0, 1)
    righta(100, -400, wait=False)
    turn(90, 180)

if __name__ == "__main__":
    set_heading(0)
    run_5()