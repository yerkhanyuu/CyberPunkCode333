from Base import *
def run_3():
    """Заезд №3"""
    print_battery()
    set_heading(0)

    righta_dc(100, 80)
    righta(100, -50)
    righta_dc(100, 800)

if __name__ == "__main__":
    set_heading(0) 
    run_3()