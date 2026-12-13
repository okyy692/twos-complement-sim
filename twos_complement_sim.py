# -*- coding: utf-8 -*-
"""
十进制整数 → 二进制补码 动态演示程序
计算机科学基础概念可视化大作业

运行环境：Python 3.8+，仅使用标准库 tkinter，无需安装第三方依赖。
功能：
  1. 输入带符号十进制整数，选择 4 / 8 / 16 位位宽；
  2. 分步展示 真值 → 原码 → 反码 → 补码 的完整演算过程；
  3. 右侧 Canvas 以方块形式可视化每一个 bit，最高位（符号位）红色高亮；
  4. 支持「完整转换」「单步演示」「重置」，并对越界输入做溢出提示。
"""

import tkinter as tk
from tkinter import ttk, messagebox


def compute_steps(number, bit_width):
    """
    纯逻辑函数：把十进制整数转换为指定位宽的补码，并生成分步说明。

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

    # 负数：先求原码（符号位为 1，数值位为绝对值的二进制）
    abs_n = abs(number)
    origin = "1" + bin(abs_n)[2:].zfill(bit_width - 1)
    steps.append(f"2. 负数：符号位置 1，原码 = {origin}")

    # 最小负数（如 8 位下的 -128）没有原码和反码，补码直接为 1000...0
    if number == min_val:
        comp = "1" + "0" * (bit_width - 1)
        steps.append(
            f"3. 特殊边界：{number} 没有对应的原码与反码，"
            f"补码直接取 {comp}"
        )
        return steps, False, comp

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


class TwoComplementApp:
    """图形界面主类：负责窗口布局、事件响应与 Canvas 绘制。"""

    def __init__(self, root):
        self.root = root
        self.root.title("十进制转二进制补码动态演示系统")
        self.root.geometry("1000x650")
        self.root.configure(bg="#F3F4F6")

        # 状态变量
        self.bit_width_var = tk.StringVar(value="8")
        self.step_list = []      # 当前计算得到的分步说明
        self.step_index = 0      # 单步演示的指针

        # ---------- 顶部标题栏 ----------
        header = tk.Frame(root, bg="#2C3E50", height=70)
        header.pack(fill="x")
        tk.Label(
            header,
            text="十进制转二进制补码动态演示系统",
            font=("微软雅黑", 18, "bold"),
            fg="white",
            bg="#2C3E50",
        ).pack(pady=12)

        main_frame = tk.Frame(root, bg="#F3F4F6")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=12, pady=8)

        left_frame = tk.Frame(main_frame, bg="#F3F4F6")
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=4)

        right_frame = tk.Frame(main_frame, bg="white", bd=1, relief=tk.SOLID)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=4)

        # ---------- 左侧：控制面板 ----------
        ctrl_frame = tk.LabelFrame(
            left_frame, text=" ⚙ 控制输入 ", bg="white",
            font=("微软雅黑", 11, "bold")
        )
        ctrl_frame.pack(fill=tk.X, pady=4)

        tk.Label(ctrl_frame, text="输入十进制整数：", bg="white",
                 font=("微软雅黑", 10)).grid(row=0, column=0, padx=6, pady=6, sticky="w")
        self.entry_num = ttk.Entry(ctrl_frame, width=18, font=("Consolas", 11))
        self.entry_num.grid(row=0, column=1, padx=4, pady=6)
        self.entry_num.insert(0, "-13")

        tk.Label(ctrl_frame, text="选择位宽：", bg="white",
                 font=("微软雅黑", 10)).grid(row=0, column=2, padx=6, pady=6)
        ttk.Combobox(
            ctrl_frame, textvariable=self.bit_width_var,
            values=["4", "8", "16"], width=6, state="readonly"
        ).grid(row=0, column=3, padx=4, pady=6)

        btn_frame = tk.Frame(ctrl_frame, bg="white")
        btn_frame.grid(row=1, column=0, columnspan=4, pady=6)
        ttk.Button(btn_frame, text="完整转换", command=self.run_full_convert).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="单步演示", command=self.run_single_step).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="重置", command=self.reset_all).pack(side=tk.LEFT, padx=5)

        # ---------- 左侧：演算步骤日志 ----------
        log_frame = tk.LabelFrame(
            left_frame, text=" 📝 演算步骤日志", bg="#F3F4F6",
            font=("微软雅黑", 11, "bold")
        )
        log_frame.pack(fill=tk.BOTH, expand=True, pady=4)
        self.txt_log = tk.Text(log_frame, font=("Consolas", 10), bg="#ffffff", wrap=tk.WORD)
        self.txt_log.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=4, pady=4)
        scroll_log = ttk.Scrollbar(log_frame, command=self.txt_log.yview)
        scroll_log.pack(side=tk.RIGHT, fill=tk.Y)
        self.txt_log.config(yscrollcommand=scroll_log.set)
        self.txt_log.tag_config("warn", foreground="#C0392B")

        # ---------- 右侧：二进制比特可视化 ----------
        tk.Label(
            right_frame, text="🖥 二进制比特可视化（红色 = 符号位）",
            bg="white", font=("微软雅黑", 11, "bold")
        ).pack(pady=6)
        self.canvas_bit = tk.Canvas(right_frame, bg="#ffffff")
        self.canvas_bit.pack(fill=tk.BOTH, expand=True, padx=6, pady=6)

        self.reset_all()

    def _read_input(self):
        """读取并校验输入，返回 (number, bit_width)；非法输入弹窗并返回 None。"""
        text = self.entry_num.get().strip()
        try:
            number = int(text)
        except ValueError:
            messagebox.showerror("输入错误", "请输入合法的十进制整数（可带负号）")
            return None
        bit_width = int(self.bit_width_var.get())
        return number, bit_width

    def run_full_convert(self):
        """一次性展示全部演算步骤，并绘制最终补码的比特方块。"""
        self.txt_log.delete("1.0", tk.END)
        self.canvas_bit.delete(tk.ALL)
        parsed = self._read_input()
        if parsed is None:
            return
        number, bit_width = parsed

        self.step_list, overflow, final_bits = compute_steps(number, bit_width)
        self.step_index = len(self.step_list)

        for line in self.step_list:
            tag = "warn" if "溢出" in line else ""
            self.txt_log.insert(tk.END, line + "\n", tag)
        self.txt_log.see(tk.END)

        if not overflow and final_bits:
            self.draw_bits(final_bits)

    def run_single_step(self):
        """单步演示：第一次点击先计算，之后每次点击输出一步说明。"""
        if self.step_index == 0:
            parsed = self._read_input()
            if parsed is None:
                return
            number, bit_width = parsed
            self.step_list, overflow, final_bits = compute_steps(number, bit_width)
            self.txt_log.delete("1.0", tk.END)
            self._final_bits = final_bits
            self._overflow = overflow

        if self.step_index < len(self.step_list):
            line = self.step_list[self.step_index]
            tag = "warn" if "溢出" in line else ""
            self.txt_log.insert(tk.END, line + "\n", tag)
            self.txt_log.see(tk.END)
            self.step_index += 1

        # 最后一步输出完成后，绘制最终补码
        if self.step_index == len(self.step_list) and not self._overflow and self._final_bits:
            self.draw_bits(self._final_bits)

    def draw_bits(self, bit_str):
        """在 Canvas 上为每个 bit 绘制一个方块，最高位（符号位）红色高亮。"""
        self.canvas_bit.delete(tk.ALL)
        if not bit_str:
            return

        n = len(bit_str)
        canvas_w = self.canvas_bit.winfo_width()
        if canvas_w <= 1:
            canvas_w = 500  # 窗口尚未渲染完成时的兜底宽度

        cell_w = min(46, (canvas_w - 40) // n)
        cell_h = 54
        gap = 6
        total_w = n * cell_w + (n - 1) * gap
        start_x = max(20, (canvas_w - total_w) // 2)
        start_y = 50

        for idx, ch in enumerate(bit_str):
            x1 = start_x + idx * (cell_w + gap)
            y1 = start_y
            x2 = x1 + cell_w
            y2 = y1 + cell_h

            if idx == 0:
                # 符号位：浅红填充 + 红色边框
                self.canvas_bit.create_rectangle(
                    x1, y1, x2, y2, fill="#FFE9E9", outline="#E74C3C", width=2
                )
            else:
                self.canvas_bit.create_rectangle(
                    x1, y1, x2, y2, fill="#FFFFFF", outline="#95A5A6", width=1
                )

            self.canvas_bit.create_text(
                (x1 + x2) / 2, (y1 + y2) / 2,
                text=ch, font=("Consolas", 14, "bold")
            )

            if idx == 0:
                self.canvas_bit.create_text(
                    (x1 + x2) / 2, y2 + 12,
                    text="符号位", font=("微软雅黑", 9), fill="#E74C3C"
                )

    def reset_all(self):
        """清空输入、日志与画布，恢复初始状态。"""
        self.entry_num.delete(0, tk.END)
        self.entry_num.insert(0, "-13")
        self.bit_width_var.set("8")
        self.txt_log.delete("1.0", tk.END)
        self.canvas_bit.delete(tk.ALL)
        self.step_index = 0
        self.step_list = []
        self._final_bits = ""
        self._overflow = False
        self.txt_log.insert(tk.END, "==== 补码演示就绪，请输入数字开始 ====\n")


if __name__ == "__main__":
    root = tk.Tk()
    app = TwoComplementApp(root)
    root.mainloop()
