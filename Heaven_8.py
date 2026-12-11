from Base import *
def run_8():
    """Заезд №8"""
    print_battery()
    set_heading(0)
    lefta(100, 10)
    go(720, 15, 70, 37, 70, 1)
    turn(60, 45, pivot=RIGHT)
    go(130, 15, 60, 37, 0, 1)
    righta_dc(80, 80)
    lefta_dc(100, 150)
    go(-140, 15, 60, 37, 0, 1)
    righta(80, 100, wait=False)

    turn(60, 60, pivot=LEFT)
    go(-100, 15, 60, 37, 0, 1)

    turn(60, 34)
    go(400, 15, 80, 37, 0, 1)
    turn(80, 45)
    go(350, 40, 80, 60, 0, 1)
    turn(80, 90)

if __name__ == "__main__":
    set_heading(0) 
    run_8()