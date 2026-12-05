"""
turning.py — быстрые и точные LQR-повороты команды Heaven без рывков и зависаний.
"""

from pybricks.tools import wait, StopWatch
from config import (
    LEFT,
    RIGHT,
    TURN_K1,
    TURN_K2,
    TURN_MIN_POWER,
    TURN_TOLERANCE,
    PIVOT_K1,
    PIVOT_K2,
    PIVOT_MIN_POWER,
    PIVOT_TOLERANCE,
    NOMINAL_VOLTAGE_MV,
)
from robot import (
    hub,
    left_drive,
    right_drive,
    drive_base,
    state,
    wrap_angle,
)


def _voltage_scale():
    """Компенсация просадки напряжения батареи."""
    voltage = hub.battery.voltage()
    if voltage <= 0:
        return 1.0
    return max(0.92, min(1.12, NOMINAL_VOLTAGE_MV / voltage))


def _clamp(val, min_val, max_val):
    if val < min_val:
        return min_val
    if val > max_val:
        return max_val
    return val


def _lqr_turn_core(
    target_heading,
    max_power=90,
    pivot=None,
    k1=None,
    k2=None,
    min_power=None,
    tolerance=None,
    timeout_ms=1500,
    debug=False,
    delta_angle=None,
):
    drive_base.stop()

    is_pivot = pivot in (LEFT, RIGHT)
    gain_k1 = k1 if k1 is not None else (PIVOT_K1 if is_pivot else TURN_K1)
    gain_k2 = k2 if k2 is not None else (PIVOT_K2 if is_pivot else TURN_K2)
    p_min = min_power if min_power is not None else (PIVOT_MIN_POWER if is_pivot else TURN_MIN_POWER)
    tol = tolerance if tolerance is not None else (PIVOT_TOLERANCE if is_pivot else TURN_TOLERANCE)
    p_max = abs(max_power)

    # Оптимальный порог страгивания: сдвигает робота на последних 1.5°, но не даёт перелёта
    floor_power = 19.0 if is_pivot else 17.5

    start_heading = hub.imu.heading()
    v_scale = _voltage_scale()
    timer = StopWatch()

    last_print_ms = 0
    max_overshoot = 0.0
    expected_delta = delta_angle if delta_angle is not None else wrap_angle(target_heading - start_heading)
    turn_sign = 1 if expected_delta >= 0 else -1
    passed_halfway = False

    if debug:
        mode_name = "PIVOT RIGHT" if pivot == RIGHT else ("PIVOT LEFT" if pivot == LEFT else "TANK")
        print("\n" + "=" * 62)
        print("СТАРТ LQR [{}] | Старт: {:.2f}° -> Цель: {:.2f}° (угол: {:+.1f}°)".format(
            mode_name, start_heading, target_heading, expected_delta
        ))
        print("K1 =", gain_k1, "| K2 =", gain_k2, "| MIN_PWR =", p_min, "| TOL =", tol)
        print("-" * 62)
        print("Время(мс) | Курс(°) | Осталось(°) | Скор.(°/с) | Мощность")
        print("-" * 62)

    if pivot == RIGHT:
        right_drive.hold()
    elif pivot == LEFT:
        left_drive.hold()

    while True:
        elapsed = timer.time()
        if elapsed > timeout_ms:
            if debug:
                print("!!! ВЫХОД ПО ТАЙМАУТУ ({} мс) !!!".format(timeout_ms))
            break

        current_heading = hub.imu.heading()
        err = wrap_angle(target_heading - current_heading)
        gyro_z = hub.imu.angular_velocity()[2]

        if debug:
            if abs(err) < abs(expected_delta) * 0.5:
                passed_halfway = True
            if passed_halfway:
                overshoot = -err * turn_sign
                if overshoot > max_overshoot:
                    max_overshoot = overshoot

        # 1. Мгновенный выход при попадании в допуск
        if abs(err) <= tol and abs(gyro_z) < 15.0:
            break

        # 2. Внутри допуска не даём импульсов — убираем дребезг
        if abs(err) <= tol:
            left_drive.dc(0)
            right_drive.dc(0)
            wait(5)
            continue

        # 3. Короткий разгон в первые 45 мс
        ramp_limit = p_max
        if elapsed < 45:
            ramp_limit = max(p_min, p_max * (elapsed / 45.0))

        raw_power = (gain_k1 * err + gain_k2 * gyro_z) * v_scale
        power = _clamp(raw_power, -ramp_limit, ramp_limit)

        # 4. Плавное снижение минимальной мощности на последних 5.0° до цели
        if abs(err) < 5.0:
            effective_min = floor_power + (p_min - floor_power) * (abs(err) / 5.0)
        else:
            effective_min = p_min

        if abs(power) < effective_min:
            power = effective_min if err > 0 else -effective_min

        if pivot is None:
            left_drive.dc(power)
            right_drive.dc(-power)
        elif pivot == RIGHT:
            left_drive.dc(power)
        elif pivot == LEFT:
            right_drive.dc(-power)

        if debug and (elapsed - last_print_ms >= 40):
            last_print_ms = elapsed
            print(
                "{:8d} | {:7.2f} | {:+11.2f} | {:+10.1f} | {:+8.1f}".format(
                    elapsed, current_heading, err, gyro_z, power
                )
            )

        wait(5)

    elapsed_ms = timer.time()
    left_drive.hold()
    right_drive.hold()
    wait(60 if not debug else 150)

    if debug:
        final_heading = hub.imu.heading()
        final_err = wrap_angle(target_heading - final_heading)
        actual_delta = wrap_angle(final_heading - start_heading)
        print("-" * 62)
        print("ИТОГ ПОВОРОТА:")
        print("  Время выполнения      :", elapsed_ms, "мс")
        print("  Повернул по факту     : {:+.2f}° (цель: {:+.1f}°)".format(actual_delta, expected_delta))
        print("  Итоговый курс на поле : {:.2f}° (цель: {:.2f}°)".format(final_heading, target_heading))
        print("  Финальная ошибка      : {:+.2f}°".format(final_err))
        print("  Макс. перелёт инерции : {:.2f}°".format(max_overshoot))
        print("=" * 62 + "\n")


def turn(
    power,
    angle,
    pivot=None,
    k1=None,
    k2=None,
    min_power=None,
    tolerance=None,
    timeout_ms=1500,
    debug=False,
):
    """Относительный поворот на заданный угол (+ вправо, - влево)."""
    if angle == 0:
        return
    state.heading = wrap_angle(state.heading + float(angle))
    _lqr_turn_core(
        state.heading,
        max_power=power,
        pivot=pivot,
        k1=k1,
        k2=k2,
        min_power=min_power,
        tolerance=tolerance,
        timeout_ms=timeout_ms,
        debug=debug,
        delta_angle=float(angle),
    )


def turn_to(
    power,
    target_angle,
    pivot=None,
    k1=None,
    k2=None,
    min_power=None,
    tolerance=None,
    timeout_ms=1500,
    debug=False,
):
    """Поворот на абсолютный курс поля."""
    state.heading = wrap_angle(float(target_angle))
    _lqr_turn_core(
        state.heading,
        max_power=power,
        pivot=pivot,
        k1=k1,
        k2=k2,
        min_power=min_power,
        tolerance=tolerance,
        timeout_ms=timeout_ms,
        debug=debug,
    )