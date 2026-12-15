from Base import *
def run_9():
    """Заезд №8"""
    print_battery()
    set_heading(0)

    go(725, 15, 80, 37, 200, 1)
    turn(60, 45, pivot=RIGHT)
    go(130, 15, 80, 37, 0, 1)
    righta_dc(80, 80)
    lefta_dc(100, 150)
    go(-100, 15, 60, 37, 0, 1)

if __name__ == "__main__":
    set_heading(0) 
    run_9()