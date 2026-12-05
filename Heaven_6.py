from Base import *
def run_6():
    """Заезд №6"""
    print_battery()
    set_heading(0)

    lefta(80, 50, wait=False)
    righta(80, 220, wait=False)
    go(150, 15, 50, 37, 0, 1)
    turn(90, -70)
    go(485, 15, 60, 37, 90, 1)
    turn(90, 70)
    go(180, 30, 40, 30, 0, 1)
    turn(50, -90)
    go(110, 40, 40, 40, 0, 1)
    lefta(100, -60)
    righta(80, -190)
    go(-90, 40, 40, 40, 0, 1)
    righta(100, 190)
    go(-10, 40, 60, 40, 0, 1)

    turn(90, 90)
    go(-150, 15, 50, 37, 0, 1)
    turn(70, -70, pivot=RIGHT)
    go(-150, 15, 50, 37, 0, 1)
    righta(80, -250, wait=False)
    turn(70, 34)
    go(90, 15, 50, 37, 0, 1)
    righta(30, 240)
    go(-200, 15, 50, 37, 0, 1)
    turn(70, -40)
    go(-300, 15, 50, 37, 0, 1)
    turn(90, 74)

if __name__ == "__main__":
    set_heading(0)
    run_6()