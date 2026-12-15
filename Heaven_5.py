from Base import *
def run_5():
    """Заезд №5"""
    print_battery()
    set_heading(0)

    lefta(80, 80, wait=False)
    righta(50, 250, wait=False)
    go(50, 30, 40, 30, 0, 1)
    turn(70, 60, pivot=RIGHT)
    go(500, 15, 60, 37, 100, 1)
    turn(70, 30)
    go(250, 15, 80, 37, 260, 1)
    turn(70, -90)
    go(200, 15, 80, 37, 100, 1)
    turn(70, -90)
    go(150, 15, 50, 37, 0, 1)
    righta(100, -200)
    lefta(100, -80)
    go(-90, 35, 35, 35, 0, 1)
    righta(100, 200)
    turn(70, 90)


if __name__ == "__main__":
    set_heading(0)
    run_5()