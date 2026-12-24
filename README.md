# 十进制转二进制补码动态演示系统
# Two's Complement Interactive Binary Visualizer

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Stdlib](https://img.shields.io/badge/stdlib-tkinter-green.svg)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

> 计算机科学导论大作业 · 计算机科学基础概念可视化项目
> *Introduction to Computer Science project — visualizing fundamental CS concepts.*

## 📖 项目简介 / Overview

本程序演示**带符号十进制整数向二进制补码转换的完整演算流程**。支持 4 / 8 / 16 位位宽切换，分步展示「真值 → 原码 → 反码 → 补码」，右侧画布用方块逐个可视化二进制位，并将**符号位**红色高亮；支持一键完整转换、单步演示和溢出提示，帮助理解计算机底层补码的存储与运算原理。

This program walks through the complete conversion of a signed decimal integer into its **two's complement** binary representation. It supports **4 / 8 / 16-bit** widths, step by step showing *value → sign-magnitude → ones' complement → two's complement*, and renders each bit as a block on the canvas with the **sign bit** highlighted in red. It provides one-click full conversion, step-by-step demonstration, and overflow warnings to help understand how signed integers are stored and computed in computer systems.

## 🛠 运行环境 / Requirements

- Python 3.8 及以上版本 / Python 3.8 or later
- 仅使用标准库 **tkinter**，无需 `pip install` 任何第三方包
- *Standard library **tkinter** only; no third-party packages required.*

## 🚀 运行方式 / Getting Started

1. 克隆或下载本仓库代码 / Clone or download this repository；
2. 在项目目录下打开终端（命令行）/ Open a terminal in the project directory；
3. 执行 / Run:

```bash
python twos_complement_sim.py
```

运行自动化测试 / Run the test suite:

```bash
python test_cases.py
```

## 📸 运行截图 / Screenshot

下图为输入 `-13`、选择 8 位位宽时的完整转换演示（符号位红色高亮）：

*Full conversion of `-13` in 8-bit mode; the sign bit is highlighted in red.*

![程序运行截图：-13 的 8 位补码演示](./screenshot.png)

### 操作示例 / Examples

- 输入 `-13`，选择 8 位，点击「完整转换」：
  原码 `10001101` → 反码 `11110010` → 补码 `11110011`；
  *Enter `-13` with 8-bit width: sign-magnitude `10001101` → ones' complement `11110010` → two's complement `11110011`.*
- 输入 `-128`，选择 8 位：最小负数边界，补码直接为 `10000000`；
  *`-128` in 8-bit: minimum negative value, two's complement is `10000000`.*
- 输入超出位宽范围的数字（如 8 位下输入 `128`）：日志区红色提示溢出；
  *Out-of-range input (e.g. `128` in 8-bit) raises a red overflow warning in the log area.*

## 🔄 转换流程 / Conversion Flow

下图说明带符号负数从真值到补码的完整演算链路（以 `-13`、8 位为例，符号位红色高亮）：

*The diagram below traces a signed negative value from its magnitude to two's complement (`-13`, 8-bit; sign bit in red).*

![补码转换流程图](./flow-diagram.png)

## 📁 文件结构 / File Structure

| 文件 / File | 说明 / Description | 负责人 / Owner |
| --- | --- | --- |
| `twos_complement_core.py` | 补码转换核心计算：范围校验、原/反/补码转换、分步说明 / Core conversion logic: range check, sign-magnitude / ones' / two's complement, step descriptions | 张怡兴 |
| `twos_complement_sim.py` | Tkinter 图形界面：布局、事件响应、比特方块绘制 / Tkinter GUI: layout, event handlers, bit-block rendering | 杨文博 |
| `test_cases.py` | 核心逻辑自动化测试用例 / Automated test cases for the core logic | 常李佐臣 |
| `Project_Requirements_and_Design.md` | 项目需求与设计文档 / Requirements and design document | 罗祥宇 |
| `AI_Prompts_Log.md` | AI 辅助编程（Vibe Coding）记录 / AI-assisted programming (Vibe Coding) log | 罗祥宇 |
| `demo_notes.md` | 演示用例与讲稿、联调记录 / Demo cases, script notes and integration record | 李骏辉 |
| `presentation_script.md` | 中英双语录屏讲解稿：背景、代码讲解、演示步骤与答疑预案 / Bilingual recording script: overview, code walkthrough, demo steps and Q&A prep | 李骏辉 |
| `screenshot.png` | 程序运行截图 / Application screenshot | 常李佐臣 |
| `flow-diagram.png` | 补码转换流程示意图 / Conversion flow diagram | 田鸿杰 |
| `LICENSE` | MIT 开源协议文本 / MIT license text | 田鸿杰 |

## 🌿 分支说明 / Branches

| 分支 / Branch | 用途 / Purpose |
| --- | --- |
| `main` | 主分支，保存稳定可运行版本 / Stable production branch |
| `feature/core-algorithm` | 补码转换算法与溢出判断 / Complement algorithm and overflow check |
| `feature/ui-canvas` | 界面布局与画布比特绘制 / UI layout and canvas bit rendering |
| `docs/feature-proposal` | 需求设计文档、AI 辅助编程记录 / Requirements design and AI coding log |
| `feature/test` | 测试用例、运行截图、演示清单 / Test cases, screenshot and checklist |
| `feature/integration` | 联调、演示用例补充、文档校对 / Integration, demo cases and doc review |

## 👥 贡献者 / Contributors

| 姓名 / Name | 学号 / Student ID | GitHub 用户名 / Username | 角色 / Role | 负责模块 / Module |
| --- | --- | --- | --- | --- |
| 田鸿杰 | 2610250630 | okyy692 | 组长 / 仓库管理员 | 分支管理、PR 审查、冲突处理 |
| 杨文博 | 2610250935 | Handsome-YWB | UI 开发 | 界面布局、画布比特绘制 |
| 张怡兴 | 2610250880 | mortal985 | 算法开发 | 补码转换、溢出判断、边界校验 |
| 罗祥宇 | 2610250605 | Zephyr-Luo985 | 文档工程师 | 需求文档、AI 辅助编程记录 |
| 常李佐臣 | 2610251483 | Angry-squash | 测试演示 | 功能测试、截图、演示清单 |
| 李骏辉 | 2610251415 | SonicKing123 | 联调与演示 | 算法/界面模块对接联调、演示用例与讲稿整理、文档校对 |

## 📄 开源协议 / License

本项目仅供课程教学学习使用，遵循 MIT License，协议全文见 [`LICENSE`](./LICENSE)。
*This project is for course teaching and learning only, released under the MIT License; see [`LICENSE`](./LICENSE) for the full text.*
