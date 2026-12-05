from Base import *
def run_3():
    """Заезд №3"""
    print_battery()
    set_heading(0)

    righta(40, -67, wait=False)
    go(675, 15, 80, 37, 75, 1)
    turn(90, -45)
    go(120, 30, 30, 30, 0, 1)
    righta(90, -280)
    go(-120, 30, 60, 30, 0, 1)
    turn(90, 45)
    go(-515, 15, 80, 37, 50, 1)
    turn(90, 45)
    go(380, 15, 80, 37, 20, 1)
    lefta(100, 200)
    go(-480, 15, 60, 37, 0, 1)
    turn(90, -45)
    align_wall(power=-50, reset_angle=0.0)
    lefta_dc(100, -160)
    wait(1000)
    set_heading(0)
    go(30, 30, 40, 30, 0, 1)
    turn(80, 90)
    go(650, 40, 70, 30, 0, 1)
    turn(90, -70, pivot=LEFT)
    turn(90, 70, pivot=LEFT)
    go(-580, 40, 80, 60, 0, 1)
    turn(80, -90)

if __name__ == "__main__":
    set_heading(0)  
    run_3()