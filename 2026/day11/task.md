# Day 11: Sprawling Warehouse

## Problem

The train stops at a huge storage facility. The Elves need the official North
Pole hard copy of **pi**, which is item number **2026**. The warehouse's
logistics software (your puzzle input) maps an item number to a location ID.

The software runs on a machine with a single register — the **accumulator**
(`acc`). It has only two instructions:

\- `acc = acc + X` — add `X` to the accumulator;
\- `acc = X - acc` — replace the accumulator with `X - acc`.

Either instruction may be suffixed with a condition:

\- `... if acc < Y` — run only if `acc < Y`;
\- `... if acc > Y` — run only if `acc > Y`.

Instructions run top to bottom exactly once. Start with `acc = 2026` and read
the final accumulator value.

### Example

Running the sample program on item number `2026` yields location ID `3545`.

\---

## Part 1

> What location ID does the logistics software report for item number 2026?

**Answer:** 3475220307

\---

## Part 2

The software actually does the reverse: it takes a **location ID** and returns
the item number stored there. Location IDs are arbitrary integers (may be
negative). Find **every** location ID that maps to item number `2026`.

### Example

For the sample program, exactly `40` location IDs produce item number `2026`.

> How many location IDs produce item number 2026?

**Answer:** 144448761156520

\---

## Approach

**Part 1** — straightforward simulation: parse each line, evaluate the optional
condition, apply the instruction, repeat until the program ends.

**Part 2** — instead of scanning all location IDs, work **backwards**. The final
accumulator must be `2026`; represent the set of possible values as a union of
integer intervals. For each instruction in reverse order, transform the
intervals:

\- `acc = acc + k` → `old = new - k` (shift by `-k`);
\- `acc = k - acc` → `old = k - new` (reflect around `k/2`).

When the instruction has a condition, split the input intervals into the part
where the condition is **false** (accumulator unchanged) and the part where it
is **true** (transformed). Merge and clip after every step. The answer is the
total integer count across the final interval union.




# Day 11: Sprawling Warehouse

## Условие

Поезд останавливается у огромного складского комплекса. Эльфам нужна
официальная северополюсная печатная копия числа **пи** — это товар под
номером **2026**. Складское логистическое ПО (твой puzzle input) по номеру
товара выдаёт ID его местоположения.

Программа работает на машине с единственным регистром — **аккумулятором**
(`acc`). Всего две инструкции:

\- `acc = acc + X` — прибавить `X` к аккумулятору;
\- `acc = X - acc` — заменить аккумулятор на `X - acc`.

К любой инструкции может быть добавлено условие:

\- `... if acc < Y` — выполнить, только если `acc < Y`;
\- `... if acc > Y` — выполнить, только если `acc > Y`.

Инструкции выполняются сверху вниз ровно по одному разу. Стартовое значение
`acc = 2026`, в конце нужно прочитать значение аккумулятора.

### Пример

Запуск примера из условия на номере товара `2026` даёт ID `3545`.

\---

## Часть 1

> What location ID does the logistics software report for item number 2026?

**Ответ:** 3475220307

\---

## Часть 2

На самом деле программа работает наоборот: принимает **ID местоположения** и
возвращает номер хранящегося там товара. ID — произвольные целые числа
(могут быть отрицательными). Нужно найти **все** ID, которые дают товар
номер `2026`.

### Пример

Для программы из примера ровно `40` ID дают товар `2026`.

> How many location IDs produce item number 2026?

**Ответ:** 144448761156520

\---

## Идея решения

**Часть 1** — обычная симуляция: разбираем строку, проверяем условие,
применяем инструкцию, переходим к следующей.

**Часть 2** — не перебираем все ID, а идём **назад**. Конечное значение
аккумулятора должно быть `2026`; множество возможных значений храним как
объединение целочисленных интервалов. Для каждой инструкции в обратном
порядке преобразуем интервалы:

\- `acc = acc + k` → `old = new - k` (сдвиг на `-k`);
\- `acc = k - acc` → `old = k - new` (отражение относительно `k/2`).

Если у инструкции есть условие, входные интервалы делятся на две части:
где условие **ложно** (аккумулятор не меняется) и где **истинно**
(применяется преобразование). После каждого шага интервалы сливаются и
обрезаются. Ответ — суммарное количество целых чисел в итоговом объединении.
