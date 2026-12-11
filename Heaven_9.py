from Base import *
def run_9():
    """Заезд 9"""
    print_battery()
    set_heading(0)

    go(420, 30, 50, 30, 100, 1)
    wait(500)
    lefta_dc(100, -1600)
    go(-450, 30, 65, 30, 0, 1)

if __name__ == "__main__":
    set_heading(0)
    run_9()