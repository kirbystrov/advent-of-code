# Day 12: Unfathomable Workshop

## Problem

The train finally reaches Santa's workshop. All supplies must be carried to the
receiving department at the back. An Elf hands over a schematic of the workshop
(the puzzle input).

The schematic describes **room types**. Each type has a single-character name
and can be deployed any number of times in either **recursive mode** (first
diagram after the name) or **mundane mode** (second diagram).

\- **Recursive mode** — a square grid of room names. It acts as a template that
&#x20; is automatically filled with other rooms.
\- **Mundane mode** — a square grid of walls (`#`) and empty space (`.`). Every
&#x20; mundane room has exactly one opening along each of its four outer walls;
&#x20; these are doorways to adjacent rooms.

Example:

&#x20;   Room "T":

&#x20;   92tt9
&#x20;   2929t
&#x20;   TTt2T
&#x20;   ttt29
&#x20;   99t9t

&#x20;   ##.##
&#x20;   ##..#
&#x20;   ..#..
&#x20;   #...#
&#x20;   ##.##

&#x20;   Room "t":

&#x20;   t9tt9
&#x20;   9t2tt
&#x20;   t9t9t
&#x20;   tt22t
&#x20;   9tt29

&#x20;   ##.##
&#x20;   ##..#
&#x20;   ..#..
&#x20;   #..##
&#x20;   ##.##

&#x20;   Room "9":

&#x20;   92229
&#x20;   ttt9t
&#x20;   t2ttt
&#x20;   t9t29
&#x20;   9tt9t

&#x20;   ##.##
&#x20;   ###.#
&#x20;   ..#..
&#x20;   #.###
&#x20;   ##.##

&#x20;   Room "2":

&#x20;   92299
&#x20;   222t2
&#x20;   222t2
&#x20;   9t222
&#x20;   29229

&#x20;   ##.##
&#x20;   #..##
&#x20;   ..#..
&#x20;   ##..#
&#x20;   ##.##

In both the example and the actual input, the whole workshop starts as a
**single instance of room T** (case-sensitive) deployed in recursive mode.

If every room requested by room T is immediately deployed in mundane mode,
room T's 5×5 map of room names expands into a 25×25 map of walls and floors.

Entry into the workshop is possible from any empty space in the **leftmost
column**. The receiving department is reached by ending on any empty space in
the **rightmost column**. The path with the fewest steps is required; movement
is only up, down, left, or right.

In the example, the fewest steps from the leftmost column to the rightmost
column on the 25×25 map is **40**.

That alone is not enough space. **Recursive expansion** must be performed
first:

\- **Recursive expansion** — replace each room name in the current map with an
&#x20; entire copy of that room deployed in recursive mode.
\- After all recursive expansions, deploy every room in **mundane mode**.

In the example, after **no** recursive expansions the map is 25×25; after
**one** expansion — 125×125; after **eight** expansions — 9,765,625×9,765,625.

\---

## Part 1

Start with a recursive deployment of room T, perform a total of **eight
recursive expansions**, then deploy every room in mundane mode. Find the fewest
steps from any empty space in the leftmost column to any empty space in the
rightmost column.

> What is the fewest steps required to get from any empty space in the leftmost
> column to any empty space in the rightmost column?

**Answer:** 874313188251952

\---

## Part 2

Part Two is a **gift**: no additional puzzle or code is required. For solving
Part 1, the second star is awarded automatically in celebration of the New Year
and the completion of the whole Advent.

**Answer:** (gift — no separate answer)

\---

## Approach

**Part 1** — the giant map is **not** built. Instead, each room is abstracted
by its four **ports** (the single opening on each outer wall: top, right,
bottom, left). For every room type the following are computed:

\- `M[t]` — a 4×4 matrix of distances **between ports inside the room** (BFS
&#x20; from each port on the mundane grid);
\- `S[t]` — distances from the **left edge** to each port;
\- `E[t]` — distances from each port to the **right edge**.

Then **Dijkstra on states `(r, c, p)`** is run inside a recursive diagram:
`(r, c)` is a cell of the recursive grid, `p` is the port used to enter/exit.
Transitions:

\- **inside the room** `(r, c)`: from port `p` to port `q` with cost
&#x20; `M[grid[r][c]][p][q]`;
\- **to a neighbouring room** `(r+dy, c+dx)`: cost `+1`, the port flips to the
&#x20; opposite `OPP[p]`.

Each recursive expansion recomputes `M`, `S`, `E` for every room type by
running Dijkstra from the relevant outer ports and combining with the previous
matrices. After **eight** iterations, Dijkstra is run once more on room `T`
and the minimum over the right edge plus `E` is taken.

This avoids materialising the 9,765,625×9,765,625 grid: only 4×4 matrices per
room type are stored, and Dijkstra runs on `N×N×4` states per room type per
expansion (N = 5 in the example).


# Day 12: Unfathomable Workshop

## Условие

Поезд наконец прибывает к мастерской Санты. Все припасы нужно отнести в
приёмный отдел в глубине мастерской. Эльф выдаёт схему мастерской (puzzle
input).

Схема описывает **типы комнат**. У каждого типа односимвольное имя, и его
можно размещать сколько угодно раз в **рекурсивном режиме** (первая диаграмма
после имени) или в **обычном режиме** (вторая диаграмма).

\- **Рекурсивный режим** — квадратная сетка имён комнат. Это шаблон, который
&#x20; автоматически заполняется другими комнатами.
\- **Обычный режим** — квадратная сетка стен (`#`) и пустого пространства
&#x20; (`.`). У каждой обычной комнаты ровно один проём на каждой из четырёх
&#x20; внешних стен; это дверные проёмы в соседние комнаты.

Пример:

&#x20;   Room "T":

&#x20;   92tt9
&#x20;   2929t
&#x20;   TTt2T
&#x20;   ttt29
&#x20;   99t9t

&#x20;   ##.##
&#x20;   ##..#
&#x20;   ..#..
&#x20;   #...#
&#x20;   ##.##

&#x20;   Room "t":

&#x20;   t9tt9
&#x20;   9t2tt
&#x20;   t9t9t
&#x20;   tt22t
&#x20;   9tt29

&#x20;   ##.##
&#x20;   ##..#
&#x20;   ..#..
&#x20;   #..##
&#x20;   ##.##

&#x20;   Room "9":

&#x20;   92229
&#x20;   ttt9t
&#x20;   t2ttt
&#x20;   t9t29
&#x20;   9tt9t

&#x20;   ##.##
&#x20;   ###.#
&#x20;   ..#..
&#x20;   #.###
&#x20;   ##.##

&#x20;   Room "2":

&#x20;   92299
&#x20;   222t2
&#x20;   222t2
&#x20;   9t222
&#x20;   29229

&#x20;   ##.##
&#x20;   #..##
&#x20;   ..#..
&#x20;   ##..#
&#x20;   ##.##

И в примере, и в реальном вводе вся мастерская изначально — **один экземпляр
комнаты T** (регистрозависимо) в рекурсивном режиме.

Если сразу разместить (в обычном режиме) все комнаты, запрошенные комнатой T,
её карта 5×5 из имён комнат развернётся в карту 25×25 из стен и пола.

Войти в мастерскую можно, стартовав с любой пустой клетки **левого
столбца**. Приёмный отдел достигается, если закончить на любой пустой клетке
**правого столбца**. Нужен путь с наименьшим числом шагов; ходить можно
только вверх, вниз, влево и вправо.

В примере минимальное число шагов от левого столбца до правого на карте 25×25
равно **40**.

Но этого недостаточно. Сначала нужно выполнить **рекурсивное расширение**:

\- **Рекурсивное расширение** — заменить каждое имя комнаты в текущей карте
&#x20; целой копией этой комнаты в рекурсивном режиме.
\- После всех рекурсивных расширений разместить все комнаты в **обычном
&#x20; режиме**.

В примере после **нуля** расширений получается карта 25×25; после **одного**
— 125×125; после **восьми** — 9 765 625×9 765 625.

\---

## Часть 1

Начать с рекурсивного размещения комнаты T, выполнить **восемь рекурсивных
расширений**, затем разместить все комнаты в обычном режиме. Найти минимальное
число шагов от любой пустой клетки левого столбца до любой пустой клетки
правого столбца.

> What is the fewest steps required to get from any empty space in the leftmost
> column to any empty space in the rightmost column?

**Ответ:** 874313188251952

\---

## Часть 2

Часть 2 — это **подарок**: никакой дополнительной задачи или кода не требуется.
За решение части 1 вторая звезда начисляется автоматически в честь Нового года
и завершения всего адвента.

**Ответ:** (подарок — отдельного ответа нет)

\---

## Идея решения

**Часть 1** — гигантская карта **не строится**. Вместо этого каждая комната
абстрагируется четырьмя **портами** (единственный проём на каждой внешней
стене: верх, право, низ, лево). Для каждого типа комнаты вычисляются:

\- `M[t]` — матрица 4×4 расстояний **между портами внутри комнаты** (BFS от
&#x20; каждого порта по обычной сетке);
\- `S[t]` — расстояния от **левого края** до каждого порта;
\- `E[t]` — расстояния от каждого порта до **правого края**.

Затем запускается **Dijkstra по состояниям `(r, c, p)`** внутри рекурсивной
диаграммы: `(r, c)` — клетка рекурсивной сетки, `p` — порт, через который
входим/выходим. Переходы:

\- **внутри комнаты** `(r, c)`: из порта `p` в порт `q` со стоимостью
&#x20; `M[grid[r][c]][p][q]`;
\- **в соседнюю комнату** `(r+dy, c+dx)`: стоимость `+1`, порт меняется на
&#x20; противоположный `OPP[p]`.

Каждое рекурсивное расширение пересчитывает `M`, `S`, `E` для каждого типа
комнаты: Dijkstra от нужных внешних портов + комбинация с предыдущими
матрицами. После **восьми** итераций запускается Dijkstra ещё раз для комнаты
`T` и берётся минимум по правому краю плюс `E`.

Это позволяет не материализовать сетку 9 765 625×9 765 625: хранятся только
матрицы 4×4 на тип комнаты, а Dijkstra работает по `N×N×4` состояниям на тип
комнаты за расширение (N = 5 в примере).
