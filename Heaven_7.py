from Base import *
def run_7():
    """Заезд 7"""
    print_battery()
    set_heading(0)
    righta(100, -10)
    righta(80, 46, wait=False)
    go(525, 15, 50, 37, 0, 1)
    lefta(-40, 300)
    righta(40, 40)
    righta(40, 20, wait=False)
    go(-145, 30, 40, 30, 0, 1)
    righta(40, -60)
    go(-320, 15, 80, 37, 0, 1)

if __name__ == "__main__":
    set_heading(0)  
    run_7()