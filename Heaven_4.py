from Base import *
def run_4():
    """Заезд №4"""
    print_battery()
    set_heading(0)

    go(500, 15, 55, 37, 100, 1)
    go(-500, 40, 80, 50, 0, 1)

if __name__ == "__main__":
    set_heading(0)
    run_4()
