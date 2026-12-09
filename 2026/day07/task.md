# Day 7: Lava Flows

## Problem

The train stops at a volcano. The Elves need an "emergency backup shovel", whose
position is described in an instruction (your puzzle input). The instruction
contains 2D points with names made of capital letters. Three kinds of lines:

| Line | Meaning |
|------|---------|
| `X is at 123,456` | X is at coordinates (123, 456) |
| `Y is -2,+8 from X` | Y = X + (-2, +8) |
| `Z is between X and Y` | Z is exactly halfway between X and Y |

Some lines are unrelated to the shovel and should be ignored.

---

## Part 1

Find the coordinates of `SHOVEL`. Some dependencies are implicit (through other
unknown points), so coordinates are computed iteratively: as soon as both
reference points of a rule are known, the rule is applied. To avoid losing
halves when dividing by 2, all coordinates are stored **doubled** (integers).

> What are the coordinates of the SHOVEL?

**Answer:** 11830,11144

---

## Part 2

Same instruction, but find coordinates of `X` (the Elves recall the barrel was
buried under a giant "X").

The algorithm is the same; only the target point differs.

> What are the coordinates of the X?

**Answer:** 12567,15474


# Day 7: Lava Flows

## Условие

Поезд останавливается у вулкана. Эльфам нужна «резервная лопата», а её
положение описано в инструкции (твой puzzle input). В инструкции — набор
2D-точек с именами из заглавных букв. Три вида строк:

| Строка | Значение |
|--------|----------|
| `X is at 123,456` | X в координатах (123, 456) |
| `Y is -2,+8 from X` | Y = X + (-2, +8) |
| `Z is between X and Y` | Z — ровно посередине между X и Y |

Часть инструкций не относится к лопате — их надо просто игнорировать.

---

## Часть 1

Нужно найти координаты точки `SHOVEL`. Часть зависимостей задана неявно
(через другие неизвестные точки), поэтому координаты вычисляются
итеративно: как только становятся известны обе точки для правила, оно
применяется. Чтобы не терять половинки при делении пополам, все координаты
храним **удвоенными** (целые числа).

> What are the coordinates of the SHOVEL?

**Ответ:** 11830,11144

---

## Часть 2

Та же инструкция, но нужно найти координаты точки `X` (эльфы помнят, что
бочку закопали под гигантским «X»).

Алгоритм тот же, меняется только искомая точка.

> What are the coordinates of the X?

**Ответ:** 12567,15474
