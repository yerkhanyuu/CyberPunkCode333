from Base import *
def run_4():
    """Заезд №3"""
    print_battery()
    set_heading(0)

    righta(40, -70, wait=False)
    go(670, 15, 80, 37, 170, 1.5)
    turn(60, -45)
    go(120, 30, 30, 30, 0, 1)
    righta(100, -280)
    go(-120, 30, 50, 30, 0, 1)
    turn(70, 45)
    go(-540, 15, 80, 37, 100, 1.5)
    turn(70, 45)
    go(380, 15, 80, 37, 50, 1)
    lefta(100, 200)
    go(-480, 15, 60, 37, 0, 1)
    turn(70, -45)
    lefta_dc(100, -160)
    align_wall(power=-35, reset_angle=0.0)
    wait(1500)
    set_heading(0)
    go(620, 30, 65, 50, 0, 1)
    turn(50, -40, pivot=LEFT)
    go(-25, 30, 80, 50, 0, 1)
    turn(80, -45)
    turn(50, 85)

    go(-700, 40, 80, 60, 0, 1)
    turn(70, -90)

if __name__ == "__main__":
    set_heading(0)  
    run_4()