from Base import *
def run_3():
    """Заезд №3"""
    print_battery()
    set_heading(0)

    righta(60, -67, wait=False)
    go(675, 15, 80, 37, 75, 1)
    turn(50, -45)
    go(140, 30, 30, 30, 0, 1)
    righta(80, -280)
    go(-140, 30, 60, 30, 0, 1)
    turn(50, 45)
    go(-550, 15, 80, 37, 50, 1)
    turn(50, 45)
    go(420, 15, 80, 37, 20, 1)
    lefta(80, 200)
    go(-530, 15, 70, 37, 0, 1)
    lefta(100, -200)
    wait(2000)
    set_heading(0)
    go(570, 40, 70, 30, 0, 1)
    turn(90, -70, pivot=LEFT)
    turn(90, 71, pivot=LEFT)
    go(-650, 40, 80, 60, 0, 1)
    turn(80, -90)

if __name__ == "__main__":
    set_heading(0)  
    run_3()