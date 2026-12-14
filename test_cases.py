# -*- coding: utf-8 -*-
"""
补码转换测试用例（测试模块）
负责人：常李佐臣（Angry-squash）

覆盖：正数、负数、零、最小负数、上下界溢出、4 / 8 / 16 位位宽。
运行方式：在项目目录下执行  python test_cases.py
"""

from twos_complement_core import compute_steps

# (输入数字, 位宽, 期望补码, 是否溢出)
CASES = [
    (13, 8, "00001101", False),
    (-13, 8, "11110011", False),
    (0, 8, "00000000", False),
    (127, 8, "01111111", False),
    (-128, 8, "10000000", False),
    (128, 8, "", True),
    (-129, 8, "", True),
    (-7, 4, "1001", False),
    (-8, 4, "1000", False),
    (32767, 16, "0111111111111111", False),
]


def main():
    passed = 0
    for num, width, expect_bits, expect_overflow in CASES:
        steps, overflow, bits = compute_steps(num, width)
        ok = (overflow == expect_overflow and bits == expect_bits)
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {num:>6} / {width:>2} 位 -> bits={bits or '(空)'} 溢出={overflow}")
        if ok:
            passed += 1
        else:
            print(f"        期望: bits={expect_bits or '(空)'} 溢出={expect_overflow}")

    print(f"\n通过 {passed}/{len(CASES)} 条用例")
    if passed != len(CASES):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
