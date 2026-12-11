# 🎄 Advent of Code

My solutions to [Advent of Code](https://adventofcode.com/) problems in **Python**.

Every day's folder contains the task description and a working `solution.py` with both parts combined.

## 📁 Structure

```
advent-of-code/
└── <year>/
    └── day<NN>/
        ├── task.md      # problem statement + answers
        └── solution.py  # solution (parts 1 and 2 in one file)
```

## 📊 Progress

| Year | Day | Title                | ⭐ | ⭐⭐ |
|-----:|----:|----------------------|:--:|:---:|
| 2026 | 01  | Dusty Shed           | ✅ | ✅  |
| 2026 | 02  | Fulminating Farmland | ✅ | ✅  |
| 2026 | 03  | Foggy Forest         | ✅ | ✅  |
| 2026 | 04  | Perilous Pier        | ✅ | ✅  |
| 2026 | 05  | Rhythmic Factory     | ✅ | ✅  |
| 2026 | 06  | Obscured Airfield    | ✅ | ✅  |
| 2026 | 07  | Lava Flows           | ✅ | ✅  |
| 2026 | 08  | Word Pass            | ✅ | ✅  |
| 2026 | 09  | Peaceful Parlor      | ✅ | ✅  |
| 2026 | 10   | Icy Expanse          | ✅ | ✅  |
| 2026 | 11   | Sprawling Warehouse  | ✅ | ✅  |


## ▶️ Running

For any day:

```bash
python 2026/day01/solution.py < 2026/day01/input.txt
```

In PowerShell redirection `<` doesn't work, so:

```powershell
Get-Content 2026\day01\input.txt | python 2026\day01\solution.py
```

## 🔒 About `input.txt`

`input.txt` files contain **personal Advent of Code inputs**. Per AoC rules they
must not be published, so they are listed in `.gitignore` and never committed.
To run someone else's solution, put your own `input.txt` next to `solution.py`.

---

## 📝 Notes on tricky days

### Day 9 — Peaceful Parlor (Part 2: the slow one)

**Part 1 (partial repair):**
Parse the grid, then iteratively deduce damaged traces. For each `.` cell,
enumerate all six tile shapes and keep only those compatible with already-known
neighbours (a known tile must agree on whether they connect in that direction;
`#` and out-of-bounds never connect). Repeatedly propagate until no more cells
can be resolved. Sum `base_time × (1 + row + 1000 × col)` over all resolved
traces. This ran in **~0.2–0.3 s** in Python on a 140×140 grid.

**Part 2 (single closed loop):**
The naive CSP/backtracking over all 19,000 cells stalls badly — hundreds of
recursive calls and **~4 minutes** without an answer, because plain constraint
propagation leaves ~1,900 ambiguous cells and the search dives too deep.
What worked was **constraint propagation plus two global prunes at every
recursion step**:

1. `propagate` — local arc-consistency between adjacent cells.
2. `check_degree` — any cell pinned to one shape must have degree exactly 2,
   and every neighbour must still allow a matching connection.
3. `check_connectivity` — the graph of *possible* connections must remain a
   single connected component; if a choice disconnects the grid, prune
   immediately.
4. Branch on the cell with the fewest remaining options (2 before 3 or 6),
   sorted for determinism.

With these prunes the search finished in **998 recursive calls, ~250 s**
(≈4 min 10 s) and produced the final loop. Summing tile times over the resolved
board gave `8755174052`.

Total wall-clock for both parts: **~4 min 15 s** (Part 1 ~0.3 s, Part 2 ~250 s).
Possible speed-up: make `check_connectivity` incremental (only re-check cells
touched by the last propagation) — the current version re-scans all 19k cells
on every branch.

---

⭐ — part 1 solved · ⭐⭐ — both parts solved

# 🎄 Advent of Code

Мои решения задач [Advent of Code](https://adventofcode.com/) на **Python**.

В каждой папке дня — условие задачи и рабочий `solution.py`, где обе части
объединены в одном файле.

## 📁 Структура

```
advent-of-code/
└── <год>/
    └── day<NN>/
        ├── task.md      # условие задачи + ответы
        └── solution.py  # решение (части 1 и 2 в одном файле)
```

## 📊 Прогресс

| Год  | День | Название             | ⭐ | ⭐⭐ |
|-----:|-----:|----------------------|:--:|:---:|
| 2026 | 01   | Dusty Shed           | ✅ | ✅  |
| 2026 | 02   | Fulminating Farmland | ✅ | ✅  |
| 2026 | 03   | Foggy Forest         | ✅ | ✅  |
| 2026 | 04   | Perilous Pier        | ✅ | ✅  |
| 2026 | 05   | Rhythmic Factory     | ✅ | ✅  |
| 2026 | 06   | Obscured Airfield    | ✅ | ✅  |
| 2026 | 07   | Lava Flows           | ✅ | ✅  |
| 2026 | 08   | Word Pass            | ✅ | ✅  |
| 2026 | 09   | Peaceful Parlor      | ✅ | ✅  |
| 2026 | 10   | Icy Expanse          | ✅ | ✅  |
| 2026 | 11   | Sprawling Warehouse  | ✅ | ✅  |

## ▶️ Запуск

Для любого дня:

```bash
python 2026/day01/solution.py < 2026/day01/input.txt
```

В PowerShell редирект `<` не работает, поэтому так:

```powershell
Get-Content 2026\day01\input.txt | python 2026\day01\solution.py
```

## 🔒 Про `input.txt`

Файлы `input.txt` содержат **персональные входные данные** Advent of Code.
По правилам AoC их нельзя публиковать, поэтому они перечислены в `.gitignore`
и в репозиторий не попадают. Чтобы запустить чужое решение, положи свой
`input.txt` рядом с `solution.py`.

---

## 📝 Заметки по сложным дням

### День 9 — Peaceful Parlor (часть 2: та самая долгая)

**Часть 1 (частичный ремонт):**
Парсим сетку, затем итеративно выводим повреждённые дорожки. Для каждой
клетки `.` перебираем все шесть форм и оставляем только совместимые с уже
известными соседями (известная клетка должна согласиться, соединяются ли
они в этом направлении; `#` и выход за границы не соединяются никогда).
Повторяем распространение, пока не перестанут появляться новые однозначные
клетки. Суммируем `base_time × (1 + row + 1000 × col)` по всем
восстановленным дорожкам. В Python на сетке 140×140 это заняло
**~0.2–0.3 с**.

**Часть 2 (единый замкнутый цикл):**
Наивный CSP/backtracking по всем 19 000 клеток встаёт намертво — сотни
рекурсивных вызовов и **~4 минуты** без ответа, потому что простое
распространение ограничений оставляет ~1 900 неоднозначных клеток, и поиск
уходит слишком глубоко. Что сработало — **распространение ограничений плюс
два глобальных отсечения на каждом шаге рекурсии**:

1. `propagate` — локальная дуговая согласованность между соседними клетками.
2. `check_degree` — любая клетка, зафиксированная в одной форме, должна
   иметь ровно 2 соединения, и каждый сосед должен всё ещё допускать
   совпадающее соединение (дешёвая проверка на вменяемость).
3. `check_connectivity` — граф *возможных* соединений должен оставаться
   одной связной компонентой; если выбор разрывает сетку — отсекаем сразу.
4. Ветвимся по клетке с наименьшим числом оставшихся вариантов (2 раньше 3
   или 6), сортируем для детерминизма.

С этими отсечениями поиск завершился за **998 рекурсивных вызовов, ~250 с**
(≈4 мин 10 с) и выдал финальный цикл. Сумма времён печати по восстановленной
плате дала `8755174052`.

Общее время на обе части: **~4 мин 15 с** (часть 1 ~0.3 с, часть 2 ~250 с).
Возможное ускорение: сделать `check_connectivity` инкрементальным
(перепроверять только клетки, затронутые последним распространением) —
текущая версия пересканирует все 19k клеток на каждой ветке.

---

⭐ — часть 1 решена · ⭐⭐ — обе части решены