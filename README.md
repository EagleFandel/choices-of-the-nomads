# Choices of the Nomads

A Ren'Py strategy narrative game set in ancient China.  
Lead a Rongdi tribe through diplomacy, warfare, and internal reform while balancing food, military strength, and diplomacy.

## 中文简介

《戎狄抉择：乱世中的抉择》是一个基于 Ren'Py 的策略叙事游戏。  
玩家扮演部落首领，在乱世中通过外交、军事与内政决策推动剧情，并在资源管理与随机事件中达成不同结局。

## Features

- Turn-based resource loop with centralized turn resolution.
- Three main routes: diplomacy, military expansion, and internal development.
- Side quests and random events integrated into the main flow.
- Multiple endings based on win/lose conditions.
- In-game overlays for resources, win conditions, and game-over screen.

## 技术结构（当前版本）

- Core state/constants: `game/core_state.rpy`
- Turn resolver: `game/core_flow.rpy`
- Entry flow: `game/script.rpy`
- Route scripts: `game/diplomacy.rpy`, `game/military.rpy`, `game/internal.rpy`
- Side quests: `game/side_quests.rpy`
- Random events: `game/random_events.rpy`
- Ending checks: `game/endings.rpy`
- UI screens: `game/screens.rpy`

## Requirements

- Ren'Py 8.3.x (recommended: 8.3.2+)

## Run Locally

1. Open Ren'Py launcher.
2. Add/import this project folder.
3. Launch the project from the Ren'Py launcher.

## Demo Paths

Classroom demonstration paths are documented in `DEMO_PATHS.md`.

## Repository

- GitHub: https://github.com/EagleFandel/choices-of-the-nomads
