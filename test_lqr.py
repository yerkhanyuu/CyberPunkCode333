"""
test_lqr.py — тестовый заезд для калибровки LQR-регулятора поворотов.
Вызывает напрямую функцию turn(..., debug=True) из turning.py.
"""

from Base import *

# ==============================================================================
# 1. КОЭФФИЦИЕНТЫ ДЛЯ ПОДБОРА (Берутся из config.py; можно переопределить здесь)
# ==============================================================================
TEST_TURN_K1 = TURN_K1
TEST_TURN_K2 = TURN_K2
TEST_TURN_MIN_POWER = TURN_MIN_POWER
TEST_TURN_TOL = TURN_TOLERANCE

TEST_PIVOT_K1 = PIVOT_K1
TEST_PIVOT_K2 = PIVOT_K2
TEST_PIVOT_MIN_POWER = PIVOT_MIN_POWER
TEST_PIVOT_TOL = PIVOT_TOLERANCE

# Параметры тестовых поворотов
TEST_POWER = 90                       # Максимальная мощность теста
TEST_ANGLES = [90, -90, 180]          # Серия углов для танкового поворота
TEST_PIVOT = True                     # Тестировать ли одноколёсные повороты (pivot)


def run_lqr_test():
    """Главная функция тестового рана LQR."""
    print_battery()
    set_heading(0.0)
    print("Начальный курс установлен: {:.2f}°".format(hub.imu.heading()))
    wait(400)

    # 1. Серия танковых поворотов (направо, налево, разворот на 180°)
    for ang in TEST_ANGLES:
        turn(
            power=TEST_POWER,
            angle=ang,
            k1=TEST_TURN_K1,
            k2=TEST_TURN_K2,
            min_power=TEST_TURN_MIN_POWER,
            tolerance=TEST_TURN_TOL,
            debug=True,
        )
        wait(500)

    # 2. Тест одноколёсных поворотов (pivot)
    if TEST_PIVOT:
        turn(
            power=TEST_POWER,
            angle=90,
            pivot=RIGHT,
            k1=TEST_PIVOT_K1,
            k2=TEST_PIVOT_K2,
            min_power=TEST_PIVOT_MIN_POWER,
            tolerance=TEST_PIVOT_TOL,
            debug=True,
        )
        wait(500)

        turn(
            power=TEST_POWER,
            angle=-90,
            pivot=LEFT,
            k1=TEST_PIVOT_K1,
            k2=TEST_PIVOT_K2,
            min_power=TEST_PIVOT_MIN_POWER,
            tolerance=TEST_PIVOT_TOL,
            debug=True,
        )


if __name__ == "__main__":
    run_lqr_test()