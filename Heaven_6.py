from Base import *
def run_6():
    """Заезд №6"""
    print_battery()
    set_heading(0)

    turn(70, -45, pivot=LEFT)
    go(300, 15, 80, 37, 100, 1)
    righta(40, 260)
    go(-300, 15, 80, 37, 0, 1)
    turn(70, 45, pivot=RIGHT)

if __name__ == "__main__":
    set_heading(0)
    run_6()