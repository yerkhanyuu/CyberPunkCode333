from Base import *
def run_2():
    """Заезд №2"""
    print_battery()
    set_heading(0)

    righta(50, 20)
    go(120, 30, 60, 30, 0, 1)
    turn(70, 45, pivot=RIGHT)
    go(510, 30, 60, 30, 0, 1)
    turn(70, -45, pivot=LEFT)
    go(150, 30, 50, 30, 0, 1)
    righta_dc(100, 105)
    wait(200)
    righta_dc(100, -50)
    wait(200)
    go(140, 40, 70, 60, 0, 1)
    wait(100)
    go(30, 50, 50, 50, 0, 1)
    go(-30, 50, 50, 50, 0, 1)
    go(30, 50, 50, 50, 0, 1)
    go(-30, 50, 50, 50, 0, 1)
    go(30, 50, 50, 50, 0, 1)
    go(-30, 50, 50, 50, 0, 1)
    go(30, 50, 50, 50, 0, 1)
    wait(100)
    righta_dc(100, 20)
    go(-250, 30, 60, 30, 0, 1)

    turn(50, 45)
    go(-300, 15, 80, 40, 0, 1)
    turn(80, 20)
    go(-200, 15, 80, 40, 0, 1)
    turn(80, -65)
    go(-230, 15, 80, 40, 0, 1)

if __name__ == "__main__":
    set_heading(0)
    run_2()