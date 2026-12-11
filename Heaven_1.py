from Base import *
def run_1():
    """Заезд №1"""
    print_battery()
    set_heading(0)

    go(500, 15, 60, 37, 0, 1)
    go(-400, 40, 80, 50, 100, 1)

if __name__ == "__main__":
    set_heading(0)
    run_1()
