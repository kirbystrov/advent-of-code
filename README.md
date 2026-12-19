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
| 2026 | 12   | Unfathomable Workshop | ✅ | ✅  |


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

### Day 12 — Unfathomable Workshop (the huge-map one)

**Part 1 (shortest path through the expanded workshop):**
The fully expanded map is 9,765,625×9,765,625 tiles — impossible to build.
Instead, each room type is abstracted by its four **ports** (the single opening
on each outer wall: top, right, bottom, left). For every room type the
following are precomputed on the mundane grid:

- `M[t]` — a 4×4 matrix of distances **between ports inside the room** (BFS
  from each port);
- `S[t]` — distances from the **left edge** to each port;
- `E[t]` — distances from each port to the **right edge**.

Then **Dijkstra on states `(r, c, p)`** is run inside a recursive diagram:
`(r, c)` is a cell of the recursive grid, `p` is the port used to enter/exit.
Transitions are either **inside the room** (port `p` → port `q` with cost
`M[grid[r][c]][p][q]`) or **to a neighbouring room** (cost `+1`, port flips to
the opposite `OPP[p]`).

Each recursive expansion recomputes `M`, `S`, `E` for every room type by
running Dijkstra from the relevant outer ports and combining with the previous
matrices. After **eight** iterations, Dijkstra is run once more on room `T`
and the minimum over the right edge plus `E` is taken.

This avoids materialising the giant grid: only 4×4 matrices per room type are
stored, and Dijkstra runs on `N×N×4` states per room type per expansion
(N = 5 in the example). The whole Part 1 runs in well under a second.

**Part 2:** a gift — no additional puzzle or code. The second star is awarded
automatically for solving Part 1, in celebration of the New Year and the
completion of the whole Advent.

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
| 2026 | 12   | Unfathomable Workshop | ✅ | ✅  |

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

### День 12 — Unfathomable Workshop (день с гигантской картой)

**Часть 1 (кратчайший путь через расширенную мастерскую):**
Полностью развёрнутая карта — 9 765 625×9 765 625 клеток, построить её
невозможно. Вместо этого каждый тип комнаты абстрагируется четырьмя
**портами** (единственный проём на каждой внешней стене: верх, право, низ,
лево). Для каждого типа комнаты на обычной сетке заранее вычисляются:

- `M[t]` — матрица 4×4 расстояний **между портами внутри комнаты** (BFS от
  каждого порта);
- `S[t]` — расстояния от **левого края** до каждого порта;
- `E[t]` — расстояния от каждого порта до **правого края**.

Затем запускается **Dijkstra по состояниям `(r, c, p)`** внутри рекурсивной
диаграммы: `(r, c)` — клетка рекурсивной сетки, `p` — порт, через который
входим/выходим. Переходы — либо **внутри комнаты** (порт `p` → порт `q` со
стоимостью `M[grid[r][c]][p][q]`), либо **в соседнюю комнату** (стоимость
`+1`, порт меняется на противоположный `OPP[p]`).

Каждое рекурсивное расширение пересчитывает `M`, `S`, `E` для каждого типа
комнаты: Dijkstra от нужных внешних портов + комбинация с предыдущими
матрицами. После **восьми** итераций запускается Dijkstra ещё раз для комнаты
`T` и берётся минимум по правому краю плюс `E`.

Это позволяет не материализовать гигантскую сетку: хранятся только матрицы
4×4 на тип комнаты, а Dijkstra работает по `N×N×4` состояниям на тип комнаты
за расширение (N = 5 в примере). Вся часть 1 выполняется заметно быстрее
секунды.

**Часть 2:** подарок — никакой дополнительной задачи или кода. Вторая звезда
начисляется автоматически за решение части 1, в честь Нового года и
завершения всего адвента.

---

⭐ — часть 1 решена · ⭐⭐ — обе части решены