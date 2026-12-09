# Day 2: Fulminating Farmland

## Problem

The train arrives at a farm that collects thunder from passing storms. A robot
moves along a long chain of coloured waypoints repeating in the order
`r o y g b v` (red, orange, yellow, green, blue, violet). The robot starts on a
red waypoint.

The robot's program (your puzzle input) is a string of letters `r o y g b v`.
Each letter tells the robot to go to the **next** waypoint of that colour. If
the robot is already on a waypoint of the requested colour, it moves to the
next one of the same colour (distance 6).

Compute the total distance the robot will travel.

### Example

Program `obbvb` → total distance `16`.

Other examples:

| Program | Distance |
|---------|---------:|
| `roygbv` | 11       |
| `vbgyor` | 30       |
| `vvvvvv` | 35       |

---

## Part 1

> Starting at a red waypoint, what distance would the program cause the robot
> to travel?

**Answer:** 3714

---

## Part 2

The Elves may rearrange the program's letters however they like. The trick: at
every step the robot should receive, from the remaining instructions, the one
that yields the **maximum** distance. Rearrange the program so that the total
distance is as large as possible.

### Example

Program `rybryb` → can be rearranged into `rrbbyy`, distance `32`.

| Program | Rearrangement | Distance |
|---------|---------------|---------:|
| `vrvbvg` | `rvvvbg` | 33 |
| `groovyyoyo` | (greedy) | 55 |
| `roygbvroygbvroygbv` | (greedy) | 103 |

> Use the Elves' trick to rearrange the instructions in the program.
> Starting at a red waypoint, what distance would the rearranged program
> cause the robot to travel?

**Answer:** 6097

# Day 2: Fulminating Farmland

## Условие

Поезд прибывает на ферму, где собирают гром из проходящих гроз. Робот на ферме
движется по длинной цепочке цветных путевых точек, повторяющихся в порядке
`r o y g b v` (red, orange, yellow, green, blue, violet). Робот стартует на
красной точке.

Программа робота (твой puzzle input) — строка из букв `r o y g b v`. Каждая
буква велит роботу идти к **следующей** точке указанного цвета. Если робот уже
стоит на точке нужного цвета, он идёт к следующей такой же (расстояние 6).

Нужно посчитать суммарное расстояние, которое пройдёт робот.

### Пример

Программа `obbvb` → расстояние `16`.

Другие примеры:

| Программа | Расстояние |
|-----------|-----------:|
| `roygbv`  | 11         |
| `vbgyor`  | 30         |
| `vvvvvv`  | 35         |

---

## Часть 1

> Starting at a red waypoint, what distance would the program cause the robot to travel?

**Ответ:** 3714

---

## Часть 2

Эльфы могут переставлять буквы программы как угодно. Трюк: на каждом шаге
робот должен получать ту инструкцию из оставшихся, которая даст **максимальное**
расстояние. Нужно переставить программу так, чтобы суммарное расстояние было
максимальным.

### Пример

Программа `rybryb` → можно переставить в `rrbbyy`, расстояние `32`.

| Программа | Перестановка | Расстояние |
|-----------|--------------|-----------:|
| `vrvbvg`  | `rvvvbg`     | 33         |
| `groovyyoyo` | (жадно)   | 55         |
| `roygbvroygbvroygbv` | (жадно) | 103    |

> Use the Elves' trick to rearrange the instructions in the program.
> Starting at a red waypoint, what distance would the rearranged program
> cause the robot to travel?

**Ответ:** 6097
