from Base import *
def run_1():
    print_battery()
    set_heading(0)
    go(300, 15, 80, 37, 0, 1)
    turn(60, 90)
    turn(60, -90)
    go(-300, 15, 80, 37, 0, 1)

if __name__ == "__main__":
    set_heading(0)
    run_1()