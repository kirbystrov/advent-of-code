# Day 4: Perilous Pier

## Problem

The train arrives at a secret northern port. The Elves need container barcodes
repaired and reprinted. Each barcode is a string of colours `r o y g b v`, but
some characters are damaged and replaced with `?` (any colour).

The printer takes **one sequence of instructions** (also a string of colours)
and repeats it until the desired length is reached (extra characters are cut
off). The shorter the sequence, the cheaper the print. For each barcode find
the minimum instruction length that produces a string matching all known
colours (`?` can be anything).

This is a problem of **minimum period of a string with wildcards**.

### Examples

| Barcode | Min instructions | Example |
|---------|-----------------:|---------|
| `rgbrgbrgbr` | 3 | `rgb` |
| `?rv` | 2 | `vr` → `vrv` |
| `o??v???y` | 5 | `ovyvo` |
| `??bg?v??` | 4 | `bvbg` |
| `??b?????` | 1 | `b` |
| `???` | 1 | `r` |

Sum for the example: **16**.

---

## Part 1

Each line of the puzzle input is a separate barcode. Find the sum of minimum
instruction lengths over all barcodes.

> What is the total number of required instructions?

**Answer:** 7971

---

## Part 2

The input is not a list of barcodes but **one** long barcode broken up by
random newlines. Join everything into a single string (no spaces or `\n`) and
find the minimum period again.

> What is the fewest number of instructions required to reprint the single
> giant barcode?

**Answer:** 1655

# Day 4: Perilous Pier

## Условие

Поезд прибывает в секретный северный порт. Эльфам нужны штрихкоды на
контейнерах — их надо восстановить и заново напечатать. Каждый штрихкод —
строка из цветов `r o y g b v`, но часть символов повреждена и заменена
на `?` (любой цвет).

Принтер берёт **одну последовательность инструкций** (тоже строка из цветов)
и повторяет её, пока не получится нужная длина (лишнее обрезается). Чем
короче эта последовательность — тем дешевле печать. Нужно для каждого
штрихкода найти минимально возможную длину инструкций, при которой
получится строка, совпадающая с известными цветами (на месте `?` может
быть что угодно).

Это задача про **минимальный период строки с wildcard-ами**.

### Примеры

| Штрихкод | Мин. инструкций | Пример |
|----------|----------------:|--------|
| `rgbrgbrgbr` | 3 | `rgb` |
| `?rv` | 2 | `vr` → `vrv` |
| `o??v???y` | 5 | `ovyvo` |
| `??bg?v??` | 4 | `bvbg` |
| `??b?????` | 1 | `b` |
| `???` | 1 | `r` |

Сумма для примера: **16**.

---

## Часть 1

Каждая строка puzzle input — отдельный штрихкод. Найти сумму минимальных
длин инструкций по всем штрихкодам.

> What is the total number of required instructions?

**Ответ:** 7971

---

## Часть 2

Входные данные — не список штрихкодов, а **один** длинный штрихкод,
просто разбитый случайными переводами строк. Склеиваем всё в одну строку
(без пробелов и `\\n`) и снова ищем минимальный период.

> What is the fewest number of instructions required to reprint the single giant barcode?

**Ответ:** 1655
