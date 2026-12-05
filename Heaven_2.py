from Base import *
def run_2():
    """Заезд №2"""
    print_battery()
    set_heading(0)

    go(780, 15, 60, 37, 100, 1)
    turn(80, -38, pivot=LEFT)
    go(50, 30, 30, 30, 0, 1)
    wait(2000)
    righta_dc(100, 420)
    go(-50, 30, 30, 30, 0, 1)
    turn(90, 38, pivot=LEFT)
    go(-780, 15, 80, 37, 100, 1)

if __name__ == "__main__":
    set_heading(0) 
    run_2()