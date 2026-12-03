"""
turning.py — плавные и точные LQR-повороты команды Heaven без рывков и дребезга.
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
    max_power=80,
    pivot=None,
    k1=None,
    k2=None,
    min_power=None,
    tolerance=None,
    timeout_ms=1500,
):
    drive_base.stop()

    is_pivot = pivot in (LEFT, RIGHT)
    gain_k1 = k1 if k1 is not None else (PIVOT_K1 if is_pivot else TURN_K1)
    gain_k2 = k2 if k2 is not None else (PIVOT_K2 if is_pivot else TURN_K2)
    p_min = min_power if min_power is not None else (PIVOT_MIN_POWER if is_pivot else TURN_MIN_POWER)
    tol = tolerance if tolerance is not None else (PIVOT_TOLERANCE if is_pivot else TURN_TOLERANCE)
    p_max = abs(max_power)

    # Низкий нижний порог на последних градусах — убирает удары влево-вправо у нуля
    floor_power = 16.0 if is_pivot else 13.0

    v_scale = _voltage_scale()
    timer = StopWatch()

    if pivot == RIGHT:
        right_drive.hold()
    elif pivot == LEFT:
        left_drive.hold()

    while True:
        elapsed = timer.time()
        if elapsed > timeout_ms:
            break

        current_heading = hub.imu.heading()
        err = wrap_angle(target_heading - current_heading)
        gyro_z = hub.imu.angular_velocity()[2]

        # 1. Мгновенный выход при попадании в допуск и гашении скорости вращения
        if abs(err) <= tol and abs(gyro_z) < 5.0:
            break

        # 2. Внутри допуска не даём импульсов (убираем дребезг редукторов)
        if abs(err) <= tol:
            left_drive.dc(0)
            right_drive.dc(0)
            wait(5)
            continue

        # 3. Плавный разгон в первые 80 мс (убираем рывок при старте поворота)
        ramp_limit = p_max
        if elapsed < 80:
            ramp_limit = max(p_min, p_max * (elapsed / 80.0))

        raw_power = (gain_k1 * err + gain_k2 * gyro_z) * v_scale
        power = _clamp(raw_power, -ramp_limit, ramp_limit)

        # 4. Плавное снижение минимальной мощности за 4.5° до цели
        if abs(err) < 4.5:
            effective_min = floor_power + (p_min - floor_power) * (abs(err) / 4.5)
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

        wait(5)

    left_drive.hold()
    right_drive.hold()
    wait(60)


def turn(power, angle, pivot=None, k1=None, k2=None, tolerance=None, timeout_ms=1500):
    if angle == 0:
        return
    state.heading = wrap_angle(state.heading + float(angle))
    _lqr_turn_core(state.heading, power, pivot, k1, k2, tolerance=tolerance, timeout_ms=timeout_ms)


def turn_to(power, target_angle, pivot=None, k1=None, k2=None, tolerance=None, timeout_ms=1500):
    state.heading = wrap_angle(float(target_angle))
    _lqr_turn_core(state.heading, power, pivot, k1, k2, tolerance=tolerance, timeout_ms=timeout_ms)