# -*- coding: utf-8 -*-
"""
补码转换核心计算模块（算法模块）
负责人：张怡兴（mortal985）

本模块只负责纯计算逻辑，不依赖任何图形界面组件：
  - 范围校验与溢出判断；
  - 真值 → 原码 → 反码 → 补码 的分步演算；
  - 为每一步生成中文说明文本，供界面日志输出。

运行环境：Python 3.8+，仅使用标准库。
"""


def compute_steps(number, bit_width):
    """
    把十进制整数转换为指定位宽的补码，并生成分步说明。

    参数：
        number: 十进制整数（可为负）
        bit_width: 二进制位宽（4 / 8 / 16）

    返回：
        steps: list[str]，每一步的中文说明文本
        overflow: bool，是否超出该位宽补码表示范围
        final_bits: str，最终补码字符串；溢出时为空字符串
    """
    steps = []
    min_val = -(1 << (bit_width - 1))
    max_val = (1 << (bit_width - 1)) - 1

    # 范围校验：超出表示范围直接判为溢出
    if not (min_val <= number <= max_val):
        steps.append(
            f"【溢出】输入 {number} 超出 {bit_width} 位补码表示范围 "
            f"[{min_val}, {max_val}]"
        )
        return steps, True, ""

    steps.append(f"1. 输入真值：{number}，位宽 {bit_width} 位")

    # 正数：原码、反码、补码完全相同
    if number >= 0:
        origin = bin(number)[2:].zfill(bit_width)
        steps.append(f"2. 正数：原码、反码、补码相同，原码 = {origin}")
        steps.append(f"3. 最终补码：{origin}")
        return steps, False, origin

    # 最小负数（如 8 位下的 -128）没有原码和反码，补码直接为 1000...0
    if number == min_val:
        comp = "1" + "0" * (bit_width - 1)
        steps.append(f"2. 负数：{number} 是最小负数，没有对应的原码与反码")
        steps.append(
            f"3. 特殊边界：补码直接取 {comp}"
        )
        return steps, False, comp

    # 负数：先求原码（符号位为 1，数值位为绝对值的二进制）
    abs_n = abs(number)
    origin = "1" + bin(abs_n)[2:].zfill(bit_width - 1)
    steps.append(f"2. 负数：符号位置 1，原码 = {origin}")

    # 反码：符号位不变，数值位按位取反
    inv = "1" + "".join(
        "1" if c == "0" else "0" for c in origin[1:]
    )
    steps.append(f"3. 数值位按位取反，反码 = {inv}")

    # 补码：反码加 1
    comp_int = int(inv, 2) + 1
    comp = bin(comp_int)[2:].zfill(bit_width)
    steps.append(f"4. 反码加 1，得到补码 = {comp}")
    return steps, False, comp


if __name__ == "__main__":
    # 自测：打印典型用例的演算结果，便于人工核对教材规则
    demo_cases = [(13, 8), (-13, 8), (0, 8), (-128, 8), (128, 8), (-8, 4)]
    for num, width in demo_cases:
        steps, overflow, bits = compute_steps(num, width)
        print(f"输入 {num}，{width} 位：溢出={overflow}，补码={bits}")
        for line in steps:
            print("   " + line)
        print("-" * 50)
