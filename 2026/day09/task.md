# Day 9: Peaceful Parlor

## Problem

An ice cream parlour's soft-serve machine broke. Inside is a grid of traces on
a PCB. Your puzzle input is a sketch of the damaged side of the board. Symbols:

| Symbol | Meaning |
|--------|---------|
| `#` | obstruction, no trace passes |
| `.` | damaged trace (unknown shape) |
| `\|` | vertical trace (top + bottom) |
| `-` | horizontal (left + right) |
| `F` | bottom + right |
| `7` | bottom + left |
| `L` | top + right |
| `J` | top + left |

Traces always connect in exactly two directions (no T-junctions). So many
damaged cells can be deduced unambiguously.

### Print time

Base cost: `|`=2, `-`=3, `F`=5, `7`=7, `L`=11, `J`=13.

Position factor = `1 + r + 1000*c` (r = row from top, c = column from left).

Tile print time = base × factor.

---

## Part 1

Recover as many damaged cells as can be deduced unambiguously (iteratively: if
a cell has only one possible shape left — pin it). Sum the print time of all
known traces (not `#`, not remaining `.`).

**Answer:** 8028864417

---

## Part 2

Now fill in **all** damaged cells so that the traces form **one closed loop**.
This is backtracking with pruning:

- **propagation** — if neighbours restrict a cell's options, shrink the set;
- **degree pruning** — a pinned cell must have exactly 2 connections, and all
  neighbours must still allow a matching connection;
- **connectivity pruning** — the graph of possible connections must stay
  connected;
- **cycle check** — when all cells are pinned, verify it is one loop.

**Answer:** 8755174052﻿


# Day 9: Peaceful Parlor
## Условие
В кафе сломался аппарат мягкого мороженого. Внутри — плата с сеткой дорожек.
Твой puzzle input — карта повреждённой стороны платы. Символы:
| Символ | Значение |
|--------|----------|
| `#` | препятствие, дорожка не проходит |
| `.` | повреждённая дорожка (неизвестная форма) |
| `\|` | вертикальная дорожка (верх + низ) |
| `-` | горизонтальная (лево + право) |
| `F` | низ + право |
| `7` | низ + лево |
| `L` | верх + право |
| `J` | верх + лево |
Дорожки всегда соединяются **ровно в двух направлениях** (нет T-образных
развилок). Значит, часть повреждённых клеток можно однозначно восстановить.
### Время печати
Базовая стоимость: `|`=2, `-`=3, `F`=5, `7`=7, `L`=11, `J`=13.
Позиционный множитель = `1 + r + 1000*c` (r — строка сверху, c — столбец слева).
Итоговое время клетки = базовая × множитель.
\---
## Часть 1
Восстанавливаем столько повреждённых клеток, сколько можно вывести
однозначно (итеративно: если у клетки остался ровно один возможный вариант —
фиксируем его). Суммируем время всех известных дорожек (не `#` и не
оставшихся `.`).
**Ответ:** 8028864417
\---
## Часть 2
Нужно достроить **все** повреждённые клетки так, чтобы все дорожки образовали
**один замкнутый цикл**. Это уже поиск с возвратом (backtracking) с
отсечениями:
\- **propagation** — если соседи ограничивают варианты клетки, сужаем множество;
\- **degree pruning** — у однозначной клетки должно быть ровно 2 соединения,
&#x20; и все соседи должны уметь к ней присоединиться;
\- **connectivity pruning** — граф возможных соединений должен оставаться связным;
\- **cycle check** — когда все клетки однозначны, проверяем, что это один цикл.
**Ответ:** 8755174052
