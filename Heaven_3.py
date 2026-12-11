from Base import *
def run_3():
    """Заезд №3"""
    print_battery()
    set_heading(0)

    righta(50, 300, wait=False)
    go(725, 15, 80, 27, 300, 1)
    turn(50, -45)
    go(190, 15, 45, 27, 0, 1)
    lefta(20, 530)
    wait(1500)
    lefta(20, -530)
    go(-185, 15, 50, 27, 0, 1)
    righta(50, -300, wait=False)
    turn(50, 45)
    go(86, 15, 45, 27, 0, 1)
    righta_dc(100, 150)
    righta(100, -50)
    wait(500)
    righta_dc(100, 500)
    go(-30, 15, 45, 27, 0, 1)
    righta(100, -450)
    go(45, 15, 45, 27, 0, 1)
    righta_dc(100, 300)
    go(-725, 15, 80, 27, 300, 1)



    
if __name__ == "__main__":
    set_heading(0) 
    run_3()