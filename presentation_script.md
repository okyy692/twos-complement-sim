# 录屏讲解稿：十进制转二进制补码动态演示系统
# Recording Script: Two's Complement Interactive Binary Visualizer

> 课程：计算机科学导论大作业 / *Introduction to Computer Science course project*
> 仓库 / Repository：https://github.com/okyy692/twos-complement-sim
> 建议时长 / Suggested length：18～22 分钟（可按老师要求删减到 10 分钟）/ *18–22 minutes (can be shortened to 10 minutes as required)*
> 说明 / Note：本稿按「画面操作提示 + 口播台词」编写，台词可直接照读；括号内为需要配合的操作。
> *This script pairs on-screen action cues with spoken lines; the lines can be read aloud directly. Actions are in parentheses.*

---

## 0. 录制前准备 / Pre-recording Checklist

**环境准备 / Environment**
- Python 3.8 及以上，仅使用标准库 tkinter，无需 `pip install` 任何第三方包；
  *Python 3.8 or later; standard library tkinter only, no third-party packages required.*
- 终端进入项目目录，先跑一遍自动化测试确认全绿 / Open a terminal in the project directory and run the test suite first:

```bash
python test_cases.py
```

- 待 10 条用例全部通过后，再启动图形程序 / Start the GUI after all 10 cases pass:

```bash
python twos_complement_sim.py
```

**演示用例顺序（建议严格按此顺序）/ Demo case order (follow this sequence)**

| 顺序 / # | 输入 / Input | 位宽 / Width | 操作 / Action | 预期结果 / Expected result |
| --- | --- | --- | --- | --- |
| 1 | `13` | 8 位 / bit | 完整转换 / Full convert | 正数，补码 `00001101`，符号位为 0 / Positive; two's complement `00001101`, sign bit 0 |
| 2 | `-13` | 8 位 / bit | 单步演示（逐次点击）/ Step-by-step | 原码 `10001101` → 反码 `11110010` → 补码 `11110011`，符号位红色高亮 / Sign-magnitude `10001101` → ones' complement `11110010` → two's complement `11110011`; sign bit highlighted in red |
| 3 | `-128` | 8 位 / bit | 完整转换 / Full convert | 最小负数边界，补码直接为 `10000000` / Minimum negative; two's complement directly `10000000` |
| 4 | `128` | 8 位 / bit | 完整转换 / Full convert | 越界溢出，日志区红色提示范围 `[-128, 127]` / Out of range; red overflow warning for `[-128, 127]` |
| 5 | `-7` | 4 位 / bit | 切换位宽后完整转换 / Switch width then convert | 4 位补码 `1001`，说明位宽不同表示不同 / 4-bit two's complement `1001`; same value differs by width |

**录屏画面建议 / Screen setup**：浏览器停在仓库主页，桌面打开终端；演示时先展示代码与 README，再切到程序窗口操作。
*Keep the repository homepage open in the browser and a terminal on the desktop; show the code and README first, then switch to the program window.*

---

## 1. 开场与选题背景（约 1.5 分钟）/ Introduction & Motivation (~1.5 min)

**画面 / Screen**：浏览器打开仓库主页，停在 README 顶部，能看到项目标题、徽章和运行截图。
*Open the repository homepage at the top of the README, showing the title, badges and screenshot.*

**口播台词 / Spoken lines**：
> 各位老师好，我们小组的大作业题目是《十进制转二进制补码动态演示系统》。
> *Good morning/afternoon, everyone. Our project is the Two's Complement Interactive Binary Visualizer.*
>
> 在计算机底层，所有带符号整数都是以二进制补码的形式存储和运算的。但在初学阶段，原码、反码、补码之间的转换规则比较抽象，课堂上看到的通常只是一串静态的 0 和 1，很难看清每一步是怎么推出来的。
> *At the hardware level, all signed integers are stored and computed in two's complement. For beginners, the conversion among sign-magnitude, ones' complement and two's complement is abstract; lectures usually show only a static string of 0s and 1s, and it is hard to see how each step is derived.*
>
> 所以我们做了一个桌面可视化程序：输入一个十进制整数、选择位宽之后，程序会分步展示「真值 → 原码 → 反码 → 补码」的完整演算过程，右侧画布用方块把每个二进制位画出来，并把符号位红色高亮，帮助大家直观理解补码的生成原理。
> *We built a desktop visualizer: after entering a decimal integer and choosing a bit width, the program walks through value → sign-magnitude → ones' complement → two's complement step by step. The canvas draws every bit as a block and highlights the sign bit in red, making the two's complement generation easy to follow.*

**操作提示 / Cue**：把 README 简介小节、运行截图依次指给镜头看。
*Point to the README overview and the screenshot in turn.*

---

## 2. 项目概览与运行环境（约 1.5 分钟）/ Overview & Requirements (~1.5 min)

**画面 / Screen**：切到仓库文件列表，再打开 README 的「运行环境 / 运行方式」小节。
*Switch to the file list, then open the README Requirements / Getting Started section.*

**口播台词 / Spoken lines**：
> 技术栈方面，本项目使用 Python 开发，图形界面只用了 Python 自带的标准库 tkinter，不依赖任何第三方安装包，同学拿到代码之后可以直接运行。
> *The project is written in Python; the GUI uses only the built-in standard library tkinter, with no third-party packages, so the code can be run directly.*
>
> 运行方式很简单：在项目目录下打开终端，执行 `python twos_complement_sim.py` 即可启动界面；执行 `python test_cases.py` 可以跑自动化测试用例。
> *Running it is simple: in a terminal in the project directory, run `python twos_complement_sim.py` to launch the GUI, and `python test_cases.py` to run the automated tests.*
>
> README 提供了中英双语说明，顶部有 Python 版本、标准库、跨平台和开源协议四个徽章，另外我们还配了一张转换流程示意图、MIT LICENSE 文件，以及一个英文 Wiki 页面。
> *The README is bilingual, with badges for Python version, standard library, cross-platform support and license at the top. We also provide a conversion flow diagram, an MIT LICENSE file, and an English Wiki page.*

**可补充的口播 / Optional line**：
> 项目整体采用「计算逻辑与界面分离」的结构：算法模块不依赖任何界面组件，界面模块只负责布局、事件响应和图形绘制，这样模块之间可以独立开发、独立测试。
> *The design separates computation from presentation: the algorithm module depends on no GUI component, while the interface module handles layout, event handling and drawing, so modules can be developed and tested independently.*

---

## 3. 补码基础知识铺垫（约 2 分钟）/ Two's Complement Basics (~2 min)

**画面 / Screen**：打开 `flow-diagram.png`（或在 README 中定位到「转换流程」小节）。
*Open `flow-diagram.png`, or the Conversion Flow section in the README.*

**口播台词 / Spoken lines**：
> 在讲代码之前，先回顾一下补码的基本规则。
> *Before the code, let's review the basic two's complement rules.*
>
> 一个二进制数的最高位是符号位：0 表示正数，1 表示负数，其余位是数值位。不同位宽能表示的范围不同：
> *The highest bit is the sign bit: 0 means positive, 1 means negative; the rest are magnitude bits. Each width covers a different range:*
> - 4 位补码范围是 `-8 ～ +7`；/ *4-bit: `-8` to `+7`;*
> - 8 位补码范围是 `-128 ～ +127`；/ *8-bit: `-128` to `+127`;*
> - 16 位补码范围是 `-32768 ～ +32767`。/ *16-bit: `-32768` to `+32767`.*
>
> 转换规则分三种情况：
> *There are three cases for conversion:*
> 1. **正数和零 / Positive and zero**：原码、反码、补码完全相同，符号位为 0，数值位直接写入绝对值的二进制；/ *sign-magnitude, ones' complement and two's complement are identical; sign bit 0, magnitude written directly;*
> 2. **普通负数 / Ordinary negative**：先写原码，符号位置 1、数值位写绝对值；再把数值位按位取反得到反码；最后反码加 1，得到补码；/ *write sign-magnitude with sign bit 1 and absolute magnitude; flip the magnitude bits for ones' complement; add 1 to obtain two's complement;*
> 3. **最小负数 / Minimum negative**：例如 8 位下的 `-128`，它没有对应的原码和反码，补码由规则单独规定为 `10000000`。/ *e.g. `-128` in 8-bit has no sign-magnitude or ones' complement; its two's complement is fixed by rule as `10000000`.*
>
> 图中以 `-13`、8 位为例：原码 `10001101`，反码 `11110010`，补码 `11110011`，红色方框标出的就是符号位。
> *The diagram uses `-13` in 8-bit: sign-magnitude `10001101`, ones' complement `11110010`, two's complement `11110011`; the red box marks the sign bit.*

**强调 / Emphasis**：最小负数是最容易出错的边界，后面代码里会专门处理。
*The minimum negative value is the most error-prone boundary, and the code handles it as a dedicated branch.*

---

## 4. 项目结构与团队分工（约 2 分钟）/ Structure & Team (~2 min)

**画面 / Screen**：回到仓库根目录文件列表，对照 README「文件结构」和「贡献者」小节。
*Return to the root file list and follow the README File Structure and Contributors sections.*

**口播台词（对照文件逐个说）/ Spoken lines**：
> 项目主要文件如下：
> *The main files are:*
>
> | 文件 / File | 职责 / Responsibility | 负责人 / Owner |
> | --- | --- | --- |
> | `twos_complement_core.py` | 补码转换核心计算：范围校验、原/反/补码转换、分步说明 / Core conversion: range check, sign-magnitude/ones'/two's complement, step descriptions | 张怡兴 |
> | `twos_complement_sim.py` | Tkinter 图形界面：布局、事件响应、比特方块绘制 / Tkinter GUI: layout, event handlers, bit-block rendering | 杨文博 |
> | `test_cases.py` | 核心逻辑自动化测试用例 / Automated test cases for the core logic | 常李佐臣 |
> | `Project_Requirements_and_Design.md` | 项目需求与设计文档 / Requirements and design document | 罗祥宇 |
> | `AI_Prompts_Log.md` | AI 辅助编程记录 / AI-assisted programming log | 罗祥宇 |
> | `demo_notes.md` | 演示用例与讲稿、联调记录 / Demo cases, script notes and integration record | 李骏辉 |
> | `screenshot.png` / `flow-diagram.png` | 运行截图与流程示意图 / Screenshot and flow diagram | 测试与文档 / Test & docs |
>
> 团队一共 6 人：田鸿杰担任组长，负责仓库与分支管理、PR 审查和冲突处理；杨文博负责 UI 界面与画布绘制；张怡兴负责核心算法与溢出判断；罗祥宇负责需求设计文档和 AI 编程记录；常李佐臣负责功能测试、截图和测试清单；李骏辉负责算法与界面模块的对接联调、演示用例与讲稿整理以及文档校对。
> *The team has six members: Tian Hongjie, the leader, manages the repository and branches, reviews PRs and resolves conflicts; Yang Wenbo builds the UI and canvas; Zhang Yixing implements the core algorithm and overflow checks; Luo Xiangyu writes the requirements/design document and AI coding log; Chang Li Zuochen handles testing, screenshots and the checklist; Li Junhui integrates the algorithm and UI modules, prepares demo cases and the script, and proofreads the documentation.*

---

## 5. 代码讲解（约 6 分钟）/ Code Walkthrough (~6 min)

### 5.1 核心算法模块 `twos_complement_core.py`（约 3 分钟）/ Core Algorithm Module (~3 min)

**画面 / Screen**：打开 `twos_complement_core.py`，定位到 `compute_steps` 函数。
*Open `twos_complement_core.py` and locate the `compute_steps` function.*

**口播台词 / Spoken lines**：
> 先看核心算法模块。这个文件只做纯计算，不 import 任何 tkinter 组件。对外只暴露一个函数 `compute_steps(number, bit_width)`：输入十进制整数和位宽，返回三样东西——`steps` 是每一步的中文说明列表，`overflow` 是是否溢出的布尔值，`final_bits` 是最终补码字符串，溢出时为空串。
> *Start with the core algorithm. This file is pure computation and imports no tkinter component. It exposes one function, `compute_steps(number, bit_width)`, which takes a decimal integer and a width, and returns three things: `steps`, a list of per-step descriptions; `overflow`, a boolean; and `final_bits`, the final two's complement string (empty on overflow).*

**逐段讲解 / Section by section**：
1. **范围校验 / Range check**：
   > 函数先按位宽算出下界 `min_val = -(1 << (bit_width - 1))` 和上界 `max_val = (1 << (bit_width - 1)) - 1`。如果输入不在 `[min_val, max_val]` 内，就追加一条溢出说明，直接返回 `overflow=True`、补码为空。这样越界输入不会继续往下做位数转换，也不会崩溃。
   > *The function first computes the lower bound `min_val = -(1 << (bit_width - 1))` and upper bound `max_val = (1 << (bit_width - 1)) - 1`. If the input is outside `[min_val, max_val]`, it appends an overflow note and returns `overflow=True` with an empty bits string, so an out-of-range value never proceeds to conversion or crashes.*
2. **正数分支 / Positive branch**：
   > 当 `number >= 0` 时，直接用 `bin` 转二进制，再 `zfill(bit_width)` 补齐到固定位宽；原码、反码、补码相同，说明里明确写出这一点。
   > *For `number >= 0`, it converts with `bin` and pads to the fixed width with `zfill(bit_width)`; sign-magnitude, ones' and two's complement are the same, which the note states explicitly.*
3. **最小负数分支 / Minimum negative branch**：
   > 当 `number == min_val` 时，进入特殊边界分支：补码直接取 `1` 后面跟 `bit_width - 1` 个 0，例如 8 位下就是 `10000000`；说明里注明它没有对应的原码和反码。这里特意单独处理，避免对 `-128` 错误地走「取反加 1」流程。
   > *When `number == min_val`, a special boundary branch returns the two's complement as `1` followed by `bit_width - 1` zeros, e.g. `10000000` in 8-bit; the note states it has no sign-magnitude or ones' complement. This dedicated branch prevents `-128` from incorrectly going through flip-and-add-one.*
4. **普通负数分支 / Ordinary negative branch**：
   > 先取绝对值写原码：符号位固定为 `1`，数值位是绝对值的二进制；再把原码的数值位逐位取反得到反码；最后把反码按二进制加 1，用 `zfill` 保证输出仍是固定位宽，得到补码。每一步都追加一条中文说明，供界面日志输出。
   > *It writes sign-magnitude from the absolute value: sign bit fixed at 1, magnitude in binary; flips the magnitude bits for ones' complement; adds 1 in binary and uses `zfill` to keep the fixed width for the two's complement. Each step appends a description for the GUI log.*

**可点出的实现细节 / Implementation notes**：
> 反码加 1 之后二进制可能进位变长，所以统一用 `zfill(bit_width)` 补齐；溢出判断同时覆盖了上界和下界，正数、负数越界都能识别。
> *After adding 1, the bit string may carry and grow longer, so `zfill(bit_width)` pads it back; the overflow check covers both upper and lower bounds, catching positive and negative out-of-range inputs.*

### 5.2 界面模块 `twos_complement_sim.py`（约 2 分钟）/ Interface Module (~2 min)

**画面 / Screen**：打开 `twos_complement_sim.py`。
*Open `twos_complement_sim.py`.*

**口播台词 / Spoken lines**：
> 界面文件定义了一个 `TwoComplementApp` 类，负责窗口布局、事件响应和画布绘制。计算逻辑通过 `from twos_complement_core import compute_steps` 引入，本文件里不写转换算法。
> *The interface file defines a `TwoComplementApp` class for window layout, event handling and canvas drawing. The computation is imported via `from twos_complement_core import compute_steps`; this file contains no conversion algorithm.*

**讲解要点 / Key points**：
- **布局 / Layout**：顶部是深色标题栏；左侧上方是控制面板（输入框、位宽下拉框、三个按钮），下方是演算步骤日志；右侧是二进制比特画布。状态变量包括当前位宽 `bit_width_var`、分步说明列表 `step_list` 和单步指针 `step_index`。
  *A dark header sits at the top; the left side has a control panel (input, width dropdown, three buttons) above the step log; the right side is the bit canvas. State variables are `bit_width_var`, the `step_list`, and the step pointer `step_index`.*
- **输入校验 `_read_input` / Input validation**：读取输入框，用 `int` 转换；如果不是合法整数，弹窗提示并返回 `None`，界面不继续处理。
  *Reads the entry and parses it with `int`; on a non-integer it shows a message box and returns `None`, so the GUI stops.*
- **完整转换 `run_full_convert` / Full conversion**：清空日志和画布后调用 `compute_steps`，把全部步骤写入日志；非溢出时调用 `draw_bits` 绘制最终补码。
  *Clears log and canvas, calls `compute_steps`, writes all steps to the log, and calls `draw_bits` to render the final bits when there is no overflow.*
- **单步演示 `run_single_step` / Step-by-step**：第一次点击先计算并保存结果，之后每次点击只输出一步说明；走到最后一步且未溢出时再绘制比特方块，方便课堂上一步一步讲解。
  *The first click computes and stores the result; each later click outputs one step; the blocks are drawn after the last step when there is no overflow, for step-by-step classroom explanation.*
- **绘制 `draw_bits` / Drawing**：遍历二进制字符串，为每个位画一个矩形方块并居中显示 0/1；下标 0 也就是最高位（符号位）用浅红填充、红色边框，并在下方标注「符号位」。每次重绘前先 `canvas.delete(tk.ALL)` 清屏，避免旧方块叠加；16 位时会根据画布宽度动态计算方块尺寸并水平居中。
  *Iterates the bit string, drawing a centered rectangle for each bit; index 0, the highest sign bit, uses a light-red fill and red outline with a "sign bit" label below. Each redraw starts with `canvas.delete(tk.ALL)` to avoid stale blocks; for 16 bits the block size is computed dynamically from the canvas width and centered horizontally.*
- **重置 `reset_all` / Reset**：恢复默认输入 `-13`、8 位，清空日志和画布，回到初始就绪状态。
  *Restores the default input `-13` and 8-bit width, clears the log and canvas, and returns to the ready state.*

### 5.3 测试模块 `test_cases.py`（约 1 分钟）/ Test Module (~1 min)

**画面 / Screen**：打开 `test_cases.py`，再跑一遍测试。
*Open `test_cases.py` and run the tests again.*

**口播台词 / Spoken lines**：
> 测试文件里列了 10 条断言用例，覆盖正数、负数、零、上界、最小负数、上下界溢出，以及 4 / 8 / 16 三种位宽。例如：
> *The file holds 10 assertion cases covering positives, negatives, zero, the upper bound, the minimum negative, upper/lower overflow, and 4/8/16-bit widths. For example:*
> - `13 / 8` 期望补码 `00001101`；/ *`13 / 8` expects `00001101`;*
> - `-13 / 8` 期望补码 `11110011`；/ *`-13 / 8` expects `11110011`;*
> - `-128 / 8` 期望补码 `10000000`；/ *`-128 / 8` expects `10000000`;*
> - `128 / 8`、`-129 / 8` 期望判定溢出；/ *`128 / 8` and `-129 / 8` expect overflow;*
> - `-7 / 4` 期望 `1001`，`32767 / 16` 期望 `0111111111111111`。/ *`-7 / 4` expects `1001`; `32767 / 16` expects `0111111111111111`.*
>
> 每条用例对比溢出标记和最终补码是否与预期一致，全部通过会打印「通过 10/10 条用例」；有失败则返回非零退出码。
> *Each case compares the overflow flag and final bits against expectations; a full pass prints "10/10 cases passed", and any failure returns a non-zero exit code.*

**操作 / Action**：终端执行 `python test_cases.py`，把 10 条 PASS 结果展示给镜头。
*Run `python test_cases.py` in the terminal and show the 10 PASS results.*

---

## 6. 现场演示（约 5 分钟）/ Live Demo (~5 min)

**画面 / Screen**：启动 `python twos_complement_sim.py`，程序窗口置前。
*Launch `python twos_complement_sim.py` and bring the program window to the front.*

### 演示 1：正数 `13`，8 位（约 1 分钟）/ Demo 1: Positive `13`, 8-bit (~1 min)

**操作 / Action**：输入 `13`，位宽选 `8`，点击「完整转换」。
*Enter `13`, select width `8`, click Full convert.*

**口播台词 / Spoken lines**：
> 先看正数。输入 `13`、8 位，点击完整转换。日志显示正数的原码、反码、补码相同，补码是 `00001101`；右侧最高位是 0，符号位高亮为蓝色/白色方块，说明这是一个正数。
> *First a positive number. Enter `13` in 8-bit and click Full convert. The log shows the sign-magnitude, ones' and two's complement are identical: `00001101`. The highest bit on the right is 0, a light/white sign-bit block, indicating a positive number.*

### 演示 2：负数 `-13`，8 位，单步演示（约 1.5 分钟）/ Demo 2: Negative `-13`, 8-bit, step-by-step (~1.5 min)

**操作 / Action**：输入 `-13`，点击「单步演示」，每讲一步点一次。
*Enter `-13`, click Step-by-step, and click once per step.*

**口播台词 / Spoken lines**：
> 再看普通负数 `-13`。这次用单步演示，逐次点击：
> *Now the ordinary negative `-13`, using step-by-step:*
> 第一步，输入真值 `-13`、位宽 8 位；/ *Step 1: input `-13`, width 8;*
> 第二步，符号位置 1，写出原码 `10001101`；/ *Step 2: sign bit 1, sign-magnitude `10001101`;*
> 第三步，数值位按位取反，得到反码 `11110010`；/ *Step 3: flip the magnitude bits, ones' complement `11110010`;*
> 第四步，反码加 1，得到补码 `11110011`。/ *Step 4: add 1, two's complement `11110011`.*
>
> 右侧画布上，最左边红色方框就是符号位，值为 1；后面七个是数值位。可以对照流程示意图核对：原码到反码只动数值位，反码到补码整体加 1。
> *On the canvas, the leftmost red box is the sign bit, 1; the other seven are magnitude bits. Cross-check with the flow diagram: only magnitude bits change from sign-magnitude to ones' complement, then the whole value adds 1 to reach two's complement.*

### 演示 3：最小负数 `-128`，8 位（约 1 分钟）/ Demo 3: Minimum negative `-128`, 8-bit (~1 min)

**操作 / Action**：输入 `-128`，点击「完整转换」。
*Enter `-128`, click Full convert.*

**口播台词 / Spoken lines**：
> 接下来是边界情况 `-128`。8 位下它是最小负数，程序识别出这一特殊分支，不再走原码、反码的流程，补码直接为 `10000000`。这也是教材里单独规定的情形。
> *Next the boundary case `-128`. In 8-bit it is the minimum negative; the program takes the special branch, skips sign-magnitude and ones' complement, and returns `10000000` directly. This is the case fixed separately by the textbook rule.*

### 演示 4：越界输入 `128`，8 位（约 1 分钟）/ Demo 4: Out-of-range `128`, 8-bit (~1 min)

**操作 / Action**：输入 `128`，点击「完整转换」。
*Enter `128`, click Full convert.*

**口播台词 / Spoken lines**：
> 再试一个越界值。8 位范围是 `-128 ～ +127`，输入 `128` 超出上界，日志区用红色文字提示溢出，右侧画布不绘制补码方块；输入 `-129` 这类低于下界的值同样会被拦下。
> *Now an out-of-range value. The 8-bit range is `-128` to `+127`; `128` exceeds the upper bound, so the log shows a red overflow warning and the canvas draws no blocks. A value below the lower bound, such as `-129`, is rejected the same way.*

### 演示 5：位宽切换 `-7`，4 位（约 0.5 分钟）/ Demo 5: Width switch `-7`, 4-bit (~0.5 min)

**操作 / Action**：位宽下拉切换到 `4`，输入 `-7`，点击「完整转换」。
*Switch the width dropdown to `4`, enter `-7`, click Full convert.*

**口播台词 / Spoken lines**：
> 最后切换位宽。同一个数在不同位宽下补码表示不同：`-7` 在 4 位下补码是 `1001`；换成 16 位则会在高位补齐符号位。这说明补码结果必须结合位宽来理解。
> *Finally, switch the width. The same value differs across widths: `-7` is `1001` in 4-bit; in 16-bit the sign bit is extended into the high bits. A two's complement result must always be read together with its width.*

**可选补充 / Optional**：输入 `abc` 等非整数，说明程序会弹窗提示「请输入合法的十进制整数」；点击「重置」可清空输入、日志和画布。
*Enter a non-integer such as `abc` to show the "please enter a valid decimal integer" dialog; Reset clears the input, log and canvas.*

---

## 7. 工程协作与质量保障（约 2 分钟）/ Collaboration & Quality Assurance (~2 min)

**画面 / Screen**：打开仓库的 Pull requests 列表和分支列表，再切到 `AI_Prompts_Log.md`。
*Open the Pull requests and branch lists, then switch to `AI_Prompts_Log.md`.*

**口播台词 / Spoken lines**：
> 协作流程上，我们按模块拆分分支：算法分支 `feature/core-algorithm`、界面分支 `feature/ui-canvas`、文档分支 `docs/feature-proposal`、测试分支 `feature/test`、联调分支 `feature/integration`；每位组员在自己的分支上提交，再通过 Pull Request 提交评审，由组长审查合并到 `main`。开发过程中我们还人为制造并解决过一次合并冲突，保留了冲突解决记录。
> *For collaboration we split branches by module: `feature/core-algorithm` for the algorithm, `feature/ui-canvas` for the UI, `docs/feature-proposal` for docs, `feature/test` for tests, and `feature/integration` for integration. Each member commits on their own branch, opens a Pull Request for review, and the leader merges to `main`. We also deliberately created and resolved one merge conflict, and kept the resolution record.*
>
> 开发方式上，本项目采用 AI 结对编程：先由 AI 生成初稿，再由组员人工阅读、调试和修正。AI 编程记录里保存了三轮代表性交互：第一轮搭 Tkinter 界面框架，第二轮实现核心转换算法，第三轮实现画布比特绘制；每一轮都记录了原始提示词、AI 输出摘要和人工修正的关键问题。
> *For development we used AI pair programming: AI generated the first draft, then members read, debugged and corrected it. The AI log keeps three representative rounds: the Tkinter framework, the core conversion algorithm, and the canvas bit drawing; each records the original prompt, an AI output summary, and the key manual fixes.*
>
> 人工修正的典型问题包括：最小负数 `-128` 的边界分支、上下界双向溢出判断、反码加 1 后的位宽补齐、符号位方向判断、画布动态尺寸与重绘清屏等。最终 10 条自动化测试用例全部通过，并配套了一份功能测试清单，覆盖正负数、零、边界值、越界输入和界面交互。
> *Typical manual fixes include the `-128` minimum-negative branch, two-sided overflow checks, padding after adding 1, the sign-bit direction, dynamic canvas sizing and redraw clearing. All 10 automated tests pass, backed by a functional checklist covering positives, negatives, zero, boundary values, out-of-range input and UI interaction.*

---

## 8. 项目亮点、不足与改进方向（约 1.5 分钟）/ Highlights, Limits & Future Work (~1.5 min)

**口播台词 / Spoken lines**：
> 总结一下项目亮点：
> *To sum up the highlights:*
> 1. **模块解耦 / Decoupled modules**：算法、界面、测试分开，核心逻辑不依赖图形库，可独立测试；/ *algorithm, interface and tests are separated; the core logic has no GUI dependency and can be tested independently;*
> 2. **零第三方依赖 / Zero third-party dependencies**：纯标准库实现，交付后可直接运行；/ *pure standard library, runnable as delivered;*
> 3. **边界覆盖完整 / Complete boundary coverage**：正数、零、普通负数、最小负数、上下界溢出都有用例覆盖；/ *cases cover positives, zero, ordinary negatives, the minimum negative and two-sided overflow;*
> 4. **过程可视化 / Visualized process**：分步日志加比特方块高亮，直观展示补码生成过程。/ *step log plus highlighted bit blocks show how the complement is built.*
>
> 不足与后续可以改进的地方：目前只做了桌面端图形界面；测试使用的是手写断言脚本，没有引入 pytest 等单元测试框架；位宽目前固定为 4 / 8 / 16，后续可以扩展到更多位宽，并增加补码与原码互逆、加减法演示等功能。
> *Limits and future work: this is a desktop GUI only; tests are hand-written assertions without a framework such as pytest; widths are fixed at 4/8/16. Future work can add more widths, inverse conversion between complement and magnitude, and addition/subtraction demonstrations.*

---

## 9. 结尾（约 0.5 分钟）/ Closing (~0.5 min)

**口播台词 / Spoken lines**：
> 以上就是我们小组《十进制转二进制补码动态演示系统》的全部内容。项目代码、需求设计文档、AI 编程记录、测试用例和演示截图都已提交到 GitHub 仓库，链接在 README 顶部。感谢各位老师观看，欢迎提问。
> *That concludes our Two's Complement Interactive Binary Visualizer. The code, requirements/design document, AI coding log, test cases and screenshots are all in the GitHub repository linked at the top of the README. Thank you for watching; questions are welcome.*

---

## 附录：可能被问到的问题与回答要点 / Appendix: Likely Questions & Key Answers

**Q1：为什么计算机要用补码，而不是直接用原码？/ Why use two's complement instead of sign-magnitude?**
> 补码可以把减法统一变成加法，负数用「模减去绝对值」的方式表示，计算机只需要一套加法器就能完成加减运算，简化了硬件设计。
> *Two's complement turns subtraction into addition: negatives are represented as modulus minus absolute value, so a single adder handles both addition and subtraction, simplifying hardware.*

**Q2：为什么 `-128` 没有原码和反码？/ Why does `-128` have no sign-magnitude or ones' complement?**
> 8 位原码和反码的范围都是 `-127 ～ +127`，表示不了 `-128`；所以最小负数的补码是由规则单独规定的，直接取 `10000000`。
> *8-bit sign-magnitude and ones' complement both range from `-127` to `+127` and cannot represent `-128`; the minimum negative's two's complement is fixed by rule as `10000000`.*

**Q3：符号位参与数值运算吗？/ Does the sign bit participate in magnitude operations?**
> 符号位表示正负，不参与普通的数值位运算；在补码加法发生溢出时，符号位可能产生进位，程序这里通过范围校验来判断是否越界。
> *The sign bit indicates sign and does not take part in ordinary magnitude operations; during complement addition it may carry on overflow, and this program uses range checks to detect out-of-range values.*

**Q4：程序是怎么判断溢出的？/ How does the program detect overflow?**
> 先按位宽算出 `[-(2^(w-1)), 2^(w-1)-1]`，输入不在这个区间内就判定溢出；同时检查上界和下界，正数、负数越界都能识别。
> *It computes the range `[-(2^(w-1)), 2^(w-1)-1]` from the width; an input outside it is overflow, checking both upper and lower bounds for positive and negative cases.*

**Q5：单步演示的状态是怎么维护的？/ How is the step-by-step state maintained?**
> 用 `step_list` 保存分步说明，用 `step_index` 记录当前走到第几步；第一次点击时计算并保存结果，之后每点击一次推进一个指针，最后一步再绘制最终补码。
> *`step_list` stores the step descriptions and `step_index` records the current step; the first click computes and stores the result, each later click advances the pointer, and the final bits are drawn after the last step.*

**Q6：AI 生成的代码靠不靠谱，你们怎么保证正确性？/ How do you ensure AI-generated code is correct?**
> AI 负责快速生成初稿，边界条件和细节方向容易出错；我们通过人工读代码、对照教材规则、编写并跑通 10 条测试用例逐条核对，重点检查最小负数、双向溢出和位宽补齐这类容易出问题的地方。
> *AI produces a fast draft, but boundary conditions and details are error-prone; we read the code manually, check it against the textbook rules, and verify it with 10 passing test cases, focusing on the minimum negative, two-sided overflow and width padding.*
