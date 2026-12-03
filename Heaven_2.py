from Base import *
def run_2():
    """Заезд №2"""
    print_battery()
    set_heading(0)

    go(780, 15, 60, 37, 100, 1)
    turn(40, -15, pivot=LEFT)
    go(25, 30, 30, 30, 0, 1)
    wait(1500)
    go(-250, 15, 80, 37, 100, 1)
    turn(60, 15, pivot=LEFT)
    go(-600, 15, 80, 37, 100, 1)

if __name__ == "__main__":
    set_heading(0) 
    run_2()