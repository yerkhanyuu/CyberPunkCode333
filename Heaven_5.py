from Base import *
def run_5():
    """Заезд №5"""
    print_battery()
    set_heading(0)

    righta(100, 400, wait=False)
    go(100, 30, 40, 30, 0, 1)
    turn(70, 45)
    go(235, 15, 60, 37, 100, 1)
    turn(70, 45)
    go(750, 15, 80, 37, 260, 1)
    turn(70, -90)
    go(340, 15, 70, 37, 120, 1)
    turn(70, 45, pivot=RIGHT)
    go(150, 15, 60, 37, 50, 1)
    go(120, 36, 36, 36, 0, 1)
    go(-70, 30, 60, 30, 0, 1)
    turn(70, 90)
    go(500, 15, 70, 37, 0, 1)
    turn(70, 45)
    go(400, 15, 70, 37, 0, 1)
    righta(100, -400, wait=False)
    turn(70, 180)

if __name__ == "__main__":
    set_heading(0)
    run_5()