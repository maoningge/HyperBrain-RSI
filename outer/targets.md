# 逐任务目标表（2026-10-27）

数据：robodojo-benchmark.com 前端数据（refs/2026-10-27-leaderboard-per-task.json），官方三种子成绩；判分问题来自 RoboDojo GitHub issues。

- 总分 = 0.1×标准泛化 + 0.1×随机泛化 + 0.2×(精度 + 长程 + 记忆 + 开放)。“权重”= 该任务从 0 做到 100 时总分涨几分。
- agent = 榜单类别为 Agent 的条目：PyRUA、HexaShell、EmbodiedEvo，及官方基线 GPT-6-Astra、GPT-5.5、DeepSeek-Flash。
- 基准目标 = 现有最好 agent 的分数；每个任务都追平 → 总分 65.06（GO-3 61.90）。冲刺参照 = 全场 63 个条目里的最好分数，每个任务都达到 → 81.2。
- “可争空间”= 权重 ×（全场最好 − 最好 agent）/100，即追到全场最好时总分能多拿几分；表内按组、组内按它从大到小排。
- 试点 = 第 1 步已做笔记的 5 个任务。

## 精度（8 个任务，每个权重 2.50）

| 任务 | 基准目标（最好 agent） | PyRUA | HexaShell | GO-3 | 冲刺参照（全场最好） | 可争空间 | 已知判分问题 | 试点 |
|---|---|---|---|---|---|---|---|---|
| build_tower | 48（HexaShell） | 23 | 48 | 100 | 100（GO-3） | 1.30 | #71 柱子按编号分组，可互换摆法被判错 |  |
| play_Xylophone | 62（PyRUA） | 62 | 58 | 100 | 100（GO-3） | 0.95 |  |  |
| plug_in_charger | 32（HexaShell） | 16 | 32 | 70 | 70（GO-3） | 0.95 |  |  |
| insert_key | 15（HexaShell） | 0 | 15 | 42 | 48（PhysicalRSI） | 0.84 |  |  |
| insert_tubes | 66（PyRUA） | 66 | 41 | 95 | 95（GO-3） | 0.72 |  |  |
| deposit_coin | 44（PyRUA） | 44 | 26 | 54 | 62（PhysicalRSI） | 0.46 |  |  |
| fasten_screws | 81（PyRUA） | 81 | 30 | 96 | 96（GO-3） | 0.40 | #53 指令/描述与场景不符 |  |
| pour_balls_into_vase | 80（HexaShell） | 66 | 80 | 72 | 80（HexaShell-preview） | 0.00 |  | ✓ |

组平均：基准目标 53.5，PyRUA 44.8，HexaShell 41.2，GO-3 78.7，冲刺参照 81.5

## 长程（8 个任务，每个权重 2.50）

| 任务 | 基准目标（最好 agent） | PyRUA | HexaShell | GO-3 | 冲刺参照（全场最好） | 可争空间 | 已知判分问题 | 试点 |
|---|---|---|---|---|---|---|---|---|
| make_kong | 2（HexaShell） | 0 | 2 | 100 | 100（GO-3） | 2.45 | #52 竖直检查漏了两张不匹配的手牌 |  |
| fill_pen_holder | 24（PyRUA） | 24 | 6 | 18 | 62（InternW0-Δ） | 0.96 |  |  |
| organize_table | 40（GPT-6-Astra） | 25 | 14 | 74 | 74（GO-3） | 0.86 | #42/#47 抽屉步骤（已修） |  |
| put_bottles_into_dustbin | 92（PyRUA） | 92 | 70 | 90 | 100（Simate-beta） | 0.19 |  | ✓ |
| play_stacking_toy | 78（PyRUA） | 78 | 58 | 78 | 78（GO-3） | 0.01 |  |  |
| classify_objects | 97（PyRUA） | 97 | 85 | 80 | 97（PyRUA_Lean） | 0.00 |  |  |
| fill_egg_holder | 21（PyRUA） | 21 | 9 | 5 | 21（PyRUA_Lean） | 0.00 |  |  |
| play_tic_tac_toe | 100（EmbodiedEvo） | 97 | 99 | 100 | 100（GO-3） | 0.00 | #54 指令没说对手回合前要回原位 |  |

组平均：基准目标 56.7，PyRUA 54.3，HexaShell 42.9，GO-3 68.2，冲刺参照 79.1

## 记忆（6 个任务，每个权重 3.33）

| 任务 | 基准目标（最好 agent） | PyRUA | HexaShell | GO-3 | 冲刺参照（全场最好） | 可争空间 | 已知判分问题 | 试点 |
|---|---|---|---|---|---|---|---|---|
| match_and_pick_from_conveyor | 86（PyRUA） | 86 | 74 | 28 | 92（InternW0-Δ） | 0.20 |  |  |
| press_by_number | 96（HexaShell） | 0 | 96 | 100 | 100（GO-3） | 0.13 | #51 指令/描述与要求顺序不符 | ✓ |
| cover_blocks | 100（PyRUA） | 100 | 100 | 100 | 100（VPP2） | 0.00 |  |  |
| imitate_sorting_sequence | 92（PyRUA） | 92 | 63 | 27 | 92（PyRUA_Lean） | 0.00 |  |  |
| swap_T | 96（HexaShell） | 92 | 96 | 96 | 96（HexaShell-preview） | 0.00 |  |  |
| swap_blocks | 80（EmbodiedEvo） | 40 | 78 | 36 | 80（EmbodiedEvo） | 0.00 |  |  |

组平均：基准目标 91.7，PyRUA 68.4，HexaShell 84.5，GO-3 64.5，冲刺参照 93.4

## 开放（8 个任务，每个权重 2.50）

| 任务 | 基准目标（最好 agent） | PyRUA | HexaShell | GO-3 | 冲刺参照（全场最好） | 可争空间 | 已知判分问题 | 试点 |
|---|---|---|---|---|---|---|---|---|
| pour_by_language | 18（PyRUA） | 18 | 0 | 100 | 100（GO-3） | 2.04 | #56 回原位判定用“或”，阶段分不更新 |  |
| store_tools_in_toolbox | 16（PyRUA） | 16 | 14 | 52 | 52（GO-3） | 0.90 |  |  |
| align_blocks | 98（EmbodiedEvo） | 76 | 78 | 88 | 98（EmbodiedEvo） | 0.00 |  |  |
| classify_objects_by_language | 95（PyRUA） | 95 | 79 | 75 | 95（PyRUA_Lean） | 0.00 |  |  |
| general_pickup | 86（PyRUA） | 86 | 82 | 16 | 86（R²SI） | 0.00 |  |  |
| pick_from_conveyor_by_image | 52（EmbodiedEvo） | 22 | 28 | 0 | 52（EmbodiedEvo） | 0.00 |  |  |
| solve_equation | 86（HexaShell） | 72 | 86 | 82 | 86（HexaShell-preview） | 0.00 | #55 未动的牌也能满足朝向检查 |  |
| stack_blocks_by_language | 100（PyRUA） | 100 | 96 | 82 | 100（PyRUA_Lean） | 0.00 |  |  |

组平均：基准目标 68.8，PyRUA 60.6，HexaShell 58.0，GO-3 61.7，冲刺参照 83.5

## 泛化（12 个任务，每个权重 0.83）

| 任务 | 基准目标（最好 agent） | PyRUA | HexaShell | GO-3 | 冲刺参照（全场最好） | 可争空间 | 已知判分问题 | 试点 |
|---|---|---|---|---|---|---|---|---|
| pour_liquid_into_cup | 20（EmbodiedEvo） | 4 | 4 | 36 | 93（PhysicalRSI） | 0.61 |  |  |
| store_laptop_and_headphones_random | 6（PyRUA） | 6 | 2 | 2 | 59（Simate-beta） | 0.44 |  |  |
| store_laptop_and_headphones | 8（HexaShell） | 3 | 8 | 6 | 57（VPP2） | 0.41 |  |  |
| hang_mugs | 27（PyRUA） | 27 | 22 | 3 | 74（VPP2） | 0.39 |  |  |
| make_toast | 26（PyRUA） | 26 | 3 | 3 | 62（VPP2） | 0.30 |  |  |
| pour_liquid_into_cup_random | 32（EmbodiedEvo） | 4 | 0 | 4 | 61（Rex_M1_preview） | 0.24 |  |  |
| make_toast_random | 17（PyRUA） | 17 | 0 | 3 | 38（VPP2） | 0.17 |  |  |
| sweep_blocks | 8（HexaShell） | 4 | 8 | 0 | 20（VPP2） | 0.10 |  |  |
| fold_clothes | 80（EmbodiedEvo） | 58 | 64 | 66 | 88（OpenWAM-α） | 0.07 |  |  |
| pack_objects_into_box_random | 39（PyRUA） | 39 | 28 | 4 | 43（Simate-beta） | 0.03 |  |  |
| stack_bowls | 92（HexaShell） | 82 | 92 | 93 | 93（GO-3） | 0.01 |  | ✓ |
| arrange_largest_number | 84（PyRUA） | 84 | 18 | 83 | 84（PyRUA_Lean） | 0.00 | #72 朝向参照不清 |  |
| arrange_largest_number_random | 76（PyRUA） | 76 | 43 | 53 | 76（PyRUA_Lean） | 0.00 |  |  |
| fold_clothes_random | 90（EmbodiedEvo） | 60 | 31 | 42 | 90（EmbodiedEvo） | 0.00 |  |  |
| hang_mugs_random | 28（PyRUA） | 28 | 16 | 1 | 28（PyRUA_Lean） | 0.00 |  |  |
| pack_objects_into_box | 53（PyRUA） | 53 | 38 | 9 | 53（PyRUA_Lean） | 0.00 |  |  |
| push_T | 100（HexaShell） | 80 | 100 | 72 | 100（HexaShell-preview） | 0.00 |  | ✓ |
| push_T_random | 92（PyRUA） | 92 | 92 | 64 | 92（PyRUA_Lean） | 0.00 |  |  |
| sort_nesting_dolls_by_size | 84（PyRUA） | 84 | 72 | 80 | 84（PyRUA_Lean） | 0.00 |  |  |
| sort_nesting_dolls_by_size_random | 56（PyRUA） | 56 | 32 | 8 | 56（PyRUA_Lean） | 0.00 |  |  |
| stack_blocks | 100（PyRUA） | 100 | 90 | 100 | 100（PyRUA_Lean） | 0.00 |  |  |
| stack_blocks_random | 100（PyRUA） | 100 | 89 | 80 | 100（PyRUA_Lean） | 0.00 |  |  |
| stack_bowls_random | 82（HexaShell） | 65 | 82 | 63 | 82（HexaShell-preview） | 0.00 |  |  |
| sweep_blocks_random | 8（PyRUA） | 8 | 8 | 0 | 8（Rex_M1_preview） | 0.00 |  |  |

组平均：基准目标 54.6，PyRUA 48.3，HexaShell 39.2，GO-3 36.4，冲刺参照 68.5

## 可争空间最大的 12 个

| 任务 | 组 | 最好 agent | 全场最好 | 可争空间（总分） | GO-3 比最好 agent 多 |
|---|---|---|---|---|---|
| make_kong | 长程 | 2（HexaShell） | 100（GO-3） | 2.45 | 2.45 |
| pour_by_language | 开放 | 18（PyRUA） | 100（GO-3） | 2.04 | 2.04 |
| build_tower | 精度 | 48（HexaShell） | 100（GO-3） | 1.30 | 1.30 |
| fill_pen_holder | 长程 | 24（PyRUA） | 62（InternW0-Δ） | 0.96 | 0.00 |
| play_Xylophone | 精度 | 62（PyRUA） | 100（GO-3） | 0.95 | 0.95 |
| plug_in_charger | 精度 | 32（HexaShell） | 70（GO-3） | 0.95 | 0.95 |
| store_tools_in_toolbox | 开放 | 16（PyRUA） | 52（GO-3） | 0.90 | 0.90 |
| organize_table | 长程 | 40（GPT-6-Astra） | 74（GO-3） | 0.86 | 0.86 |
| insert_key | 精度 | 15（HexaShell） | 48（PhysicalRSI） | 0.84 | 0.67 |
| insert_tubes | 精度 | 66（PyRUA） | 95（GO-3） | 0.72 | 0.72 |
| pour_liquid_into_cup | 泛化 | 20（EmbodiedEvo） | 93（PhysicalRSI） | 0.61 | 0.13 |
| deposit_coin | 精度 | 44（PyRUA） | 62（PhysicalRSI） | 0.46 | 0.25 |

12 个合计可争 13.0 分；全部 54 个合计 16.1 分。
