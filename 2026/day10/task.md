\# Day 10: Icy Expanse



\## Problem



The train stops at a frozen lake where time crystals are harvested by groups of

robots. Each group is isolated in its own region. Before harvesting, every robot

must be inside a specially shielded shelter at the same time.



Your puzzle input describes several regions separated by blank lines. Each

region is a grid with:



| Symbol | Meaning |

|--------|---------|

| `.` | path |

| `#` | crystal (impassable) |

| `@` | robot (starts on a path tile) |

| `S` | shelter |



A robot may only step onto paths or shelters, never onto crystals. Two robots

may not occupy the same tile at the same time.



\---



\## Part 1



For each region, find the minimum number of \*\*individual\*\* instructions

(one robot moves up/down/left/right per instruction) required to put every

robot into its own shelter. Then multiply the minima over all regions.



\### Example



First region (3 robots, 3 shelters) → 28 instructions.

Second region (4 robots) → 36.

Third region (3 robots) → 48.

Product: `28 × 36 × 48 = 48384`.



\*\*Answer:\*\* 37190016000



\---



\## Part 2



Broadcast mode: one instruction is sent to \*\*all robots at once\*\*. Each robot

tries to follow it and stays put if it cannot. Robots already in a shelter

still obey instructions and may leave — they must be brought back.



Find the minimum number of broadcast instructions so that all robots end up in

shelters simultaneously, and multiply over regions.



\### Example



First region → 21 (`RRRRDLLLLDDDDRRUURRDD`).

Second region → 16 (`DDRRRRDDLLDRDRRR`).

Third region → 34 (`RRRLDLLDDDDRRDDRRRRUULLLUURRRRDDDD`).

Product: `21 × 16 × 34 = 11424` (not the answer — the real input has more regions).



\*\*Answer:\*\* 695520000





\# Day 10: Icy Expanse



\## Условие



Поезд останавливается у замёрзшего озера, где группы роботов собирают

кристаллы времени. Каждая группа изолирована в своём регионе. Перед сбором

все роботы должны одновременно находиться в специальных защищённых

убежищах.



Твой puzzle input описывает несколько регионов, разделённых пустыми

строками. Каждый регион — сетка с символами:



| Символ | Значение |

|--------|----------|

| `.` | дорожка |

| `#` | кристалл (непроходим) |

| `@` | робот (стартует на дорожке) |

| `S` | убежище |



Робот может ходить только по дорожкам и убежищам, на кристаллы — никогда.

Два робота не могут одновременно занимать одну клетку.



\---



\## Часть 1



Для каждого региона найти минимальное число \*\*индивидуальных\*\* инструкций

(за одну инструкцию двигается один робот: вверх/вниз/влево/вправо), чтобы

каждый робот оказался в своём убежище. Затем перемножить минимумы по всем

регионам.



\### Пример



Первый регион (3 робота, 3 убежища) → 28 инструкций.

Второй регион (4 робота) → 36.

Третий регион (3 робота) → 48.

Произведение: `28 × 36 × 48 = 48384`.



\*\*Ответ:\*\* 37190016000



\---



\## Часть 2



Режим широковещания: одна инструкция отправляется \*\*всем роботам сразу\*\*.

Каждый робот пытается её выполнить, а если не может — остаётся на месте.

Роботы, уже находящиеся в убежище, тоже подчиняются инструкциям и могут

выйти из него — их придётся возвращать обратно.



Нужно найти минимальное число широковещательных инструкций, чтобы все

роботы одновременно оказались в убежищах, и перемножить по регионам.



\### Пример



Первый регион → 21 (`RRRRDLLLLDDDDRRUURRDD`).

Второй регион → 16 (`DDRRRRDDLLDRDRRR`).

Третий регион → 34 (`RRRLDLLDDDDRRDDRRRRUULLLUURRRRDDDD`).

Произведение: `21 × 16 × 34 = 11424` (это не ответ — в реальном вводе

регионов больше).



\*\*Ответ:\*\* 695520000

