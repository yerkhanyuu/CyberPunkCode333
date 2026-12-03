from Base import *
def run_4():
    """Заезд №4"""
    print_battery()
    set_heading(0)

    go(480, 15, 60, 37, 80, 1)
    go(-400, 40, 80, 70, 0, 1)

if __name__ == "__main__":
    set_heading(0)
    run_4()
