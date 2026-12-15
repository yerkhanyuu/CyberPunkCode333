from Base import *
def run_4():
    """Заезд №3"""
    print_battery()
    set_heading(0)

    righta(50, -70, wait=False)
    go(670, 15, 80, 37, 170, 1)
    turn(70, -45)
    go(120, 15, 50, 37, 0, 1)
    righta_dc(100, -280)
    go(-120, 30, 50, 30, 0, 1)
    turn(70, 45)
    go(-540, 15, 80, 37, 0, 1)
    turn(70, 45)
    go(380, 15, 70, 37, 100, 1)
    lefta(100, 200)
    go(-550, 15, 60, 37, 0, 1)
    lefta_dc(100, -160)
    wait(1500)
    set_heading(0)
    go(620, 30, 60, 50, 0, 1)
    turn(60, -40, pivot=LEFT)
    go(-25, 37, 50, 37, 0, 1)
    turn(70, -45)
    turn(70, 88)

    go(-710, 37, 80, 37, 50, 1)
    turn(70, -90)

if __name__ == "__main__":
    set_heading(0)  
    run_4()