# Day 3: Foggy Forest

## Problem

The train stops in a misty forest — the Elves are looking for petrichor. To
decide whether the forest is natural or artificial, you need to find all
squares on a tree map whose corners are trees.

The map is a grid: `#` is a tree, `.` is empty. This is your puzzle input.

---

## Part 1

Count squares **aligned to the grid** (sides parallel to the axes).

### Examples

One square:

```
#...#
.....
.....
.....
#...#
```

Five squares (four small + one large):

```
#.#.#
.....
#.#.#
.....
#.#.#
```

Thirty squares (a fully filled 5×5 square):

```
#####
#####
#####
#####
#####
```

> Analyze your map of all the trees in the area. How many squares does the map
> contain?

**Answer:** 418

---

## Part 2

Now squares may be **rotated** to any angle, not only aligned to the grid.

### Examples

One square:

```
#...#
.....
.....
.....
#...#
```

Five squares:

```
#.###
.##.#
##.##
.#.#.
.##.#
```

196 squares (a fully filled 7×7 square, all rotations):

```
#######
#######
#######
#######
#######
#######
#######
```

> Analyze your map again. Allowing for rotated squares, how many squares does
> the map contain?

**Answer:** 2544

# Day 3: Foggy Forest

## Условие

Поезд останавливается в туманном лесу — эльфы ищут петрикор. Чтобы понять,
лес натуральный или искусственный, надо найти на карте деревьев все квадраты,
в углах которых стоят деревья.

Карта — решётка: `#` — дерево, `.` — пусто. Это твой puzzle input.

---

## Часть 1

Считаем квадраты, **выровненные по сетке** (стороны параллельны осям).

### Примеры

Один квадрат:
```
#...#
.....
.....
.....
#...#
```

Пять квадратов (четыре маленьких + один большой):
```
#.#.#
.....
#.#.#
.....
#.#.#
```

Тридцать квадратов (заполненный квадрат 5×5):
```
#####
#####
#####
#####
#####
```

> Analyze your map of all the trees in the area. How many squares does the map contain?

**Ответ:** 418

---

## Часть 2

Теперь квадраты могут быть **повёрнуты** на любой угол, не только выровнены
по сетке.

### Примеры

Один квадрат:
```
#...#
.....
.....
.....
#...#
```

Пять квадратов:
```
#.###
.##.#
##.##
.#.#.
.##.#
```

196 квадратов (заполненный квадрат 7×7, все повороты):
```
#######
#######
#######
#######
#######
#######
#######
```

> Analyze your map again. Allowing for rotated squares, how many squares does the map contain?

**Ответ:** 2544