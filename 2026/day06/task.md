# Day 6: Obscured Airfield

## Problem

A new lighting system is being installed at an airfield: a large square grid of
lights, with orthogonally adjacent lights (not diagonal) connected by wires.
The wires are tangled, but there is an instruction manual (your puzzle input)
describing connections. Each line looks like:

```
7-8
5-7,6,2
```

meaning "light 7 is connected to 8", "light 5 is connected to 7, 6 and 2".
Connections are undirected. The result is a square grid.

---

## Part 1

Find the ID of the light exactly in the centre of the grid.

Idea: the grid is a grid-graph. Corners have degree 2. Take any corner A, run
BFS from it, find the neighbouring corner B at the minimum distance. The centre
is the only vertex equally distant from A and B at distance `N−1` (N = side
length).

> What is the ID of the light which is exactly in the middle of the grid?

**Answer:** 1196

---

## Part 2

The grid may be rotated and reflected. After the correct orientation:

- light **1** is at `(47, 30)`;
- light **2** is at `(29, 59)`;
- light **3** is at `(56, 35)`.

Find the coordinates of light **2026** in this coordinate system.

Idea: build "canonical" coordinates for all vertices (via BFS from three
corners). Then find a transformation (rotation + optional reflection +
translation) that maps canonical coordinates of 1, 2, 3 to the given ones.
Apply it to point 2026.

> What are the coordinates of the light with ID 2026?

**Answer:** 46,40

# Day 6: Obscured Airfield

## Условие

На аэродроме монтируют новую систему освещения: большой квадратный массив
лампочек, соседние по стороне (не по диагонали) соединены проводами. Провода
запутались, но есть инструкция (твой puzzle input), где каждая строка
описывает соединения одного светильника:

```
7-8
5-7,6,2
```

означает «светильник 7 соединён с 8», «светильник 5 соединён с 7, 6 и 2».
Связи ненаправленные. В итоге получается квадратная решётка.

---

## Часть 1

Нужно найти ID светильника ровно в центре решётки.

Идея: решётка — это граф-сетка. Углы имеют степень 2. Берём любой угол A,
BFS от него, находим соседний угол B на минимальном расстоянии. Центр —
единственная вершина, равноудалённая от A и B на расстояние `N−1`
(где N — сторона квадрата).

> What is the ID of the light which is exactly in the middle of the grid?

**Ответ:** 1196

---

## Часть 2

Сетку можно поворачивать и отражать. Известно, что после правильной
ориентации:

- светильник **1** стоит в `(47, 30)`;
- светильник **2** — в `(29, 59)`;
- светильник **3** — в `(56, 35)`.

Нужно найти координаты светильника **2026** в этой системе координат.

Идея: строим «канонические» координаты для всех вершин (через BFS от трёх
углов). Затем ищем преобразование (поворот + возможное отражение + сдвиг),
которое переводит канонические координаты 1, 2, 3 в заданные. Применяем его
к точке 2026.

> What are the coordinates of the light with ID 2026?

**Ответ:** 46,40
