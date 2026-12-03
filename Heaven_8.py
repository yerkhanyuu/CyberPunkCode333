from Base import *
def run_8():
    """Заезд №8"""
    print_battery()
    set_heading(0)

    go(720, 15, 80, 37, 70, 1)
    turn(70, 45, pivot=RIGHT)
    go(100, 50, 80, 50, 0, 1)
    righta_dc(80, 90)
    lefta_dc(80, 150)
    righta(80, 60, wait=False)
    go(-215, 15, 80, 37, 0, 1)
    lefta_dc(80, -160)

    turn(70, -90, pivot=RIGHT)
    go(-200, 15, 80, 37, 0, 1)
    turn(70, 45, pivot=LEFT)
    go(-230, 40, 80, 60, 0, 1)
    turn(70, -90)

if __name__ == "__main__":
    set_heading(0) 
    run_8()