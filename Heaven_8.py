from Base import *
def run_8():
    """Заезд 9"""
    print_battery()
    set_heading(0)

    lefta(100, -200, wait=False)
    go(500, 30, 70, 30, 0, 1)
    wait(500)
    lefta_dc(100, -1450)
    go(-450, 30, 65, 30, 0, 1)
    wait(2500)
    go(400, 60, 80, 60, 100, 1)
    go(-400, 60, 80, 60, 100, 1)

if __name__ == "__main__":
    set_heading(0)
    run_8()