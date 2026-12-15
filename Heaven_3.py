from Base import *
def run_3():
    """Заезд №3"""
    print_battery()
    set_heading(0)

    righta(50, -300, wait=False)
    go(725, 15, 80, 27, 100, 1)
    turn(70, -45)
    go(190, 15, 70, 27, 50, 1)
    lefta(33, 530)
    wait(500)
    lefta(40, -350)
    righta_dc(100, 300)
    go(-190, 15, 80, 27, 50, 1)
    turn(70, 46)
    go(-725, 15, 80, 27, 0, 1)

if __name__ == "__main__":
    set_heading(0) 
    run_3()