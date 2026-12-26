# When the game shows no number

A health bar, a stamina ring, a hidden timer: you see it change, but there is no number to type. You can still find it, by telling the search **how** it changed: up, down or not at all.

The trick is a good first search. **Do not start with "anything at all". Start with a range.**

## Look for another way first

These are quicker than any search without a number:

- **Is the number shown somewhere else?** A status screen, a shop or a tooltip may say 250 / 250.
- **Is it a Unity, Unreal or GameMaker game?** [Find the value by its name](../further/engines.md).
- **Have you already found something of the same object?** Health is often stored close to other values of the same character. Look around it in memory.

## 1. Start with a range

Make a sensible guess. It does not have to be close, it only has to include the right number.

| You look for | Type | First search |
|---|---|---|
| Health, stamina or energy, **bar full** | `f32` | `[A..B]f.0` from 1 to 10000 |
| A bar the game keeps as a part of 1 | `f32` | `[A..B]` from 0.01 to 1 |
| A timer or a speed | `f32` | `[A..B]` from 0.1 to 3000 |
| Hidden points or a counter | `u32` | `[A..B]` from 1 to 10000 |

`[A..B]f.0` is the best of them: it finds only numbers with decimals that happen to be **whole**, such as 100.0. A full bar is usually exactly that, and very little else in memory is. Use it while the bar is full; after the first hit the value may be 87.3.

Try the rows one after another, from the top. Leave 0 out of your range, because memory is full of zeros.

=== "Breeze"

    In the **SearchManager**:

    1. **Edit A** (right stick to the left): `1`. **Edit B** (right stick to the right): `10000`.
    2. Press **ZL + right stick to the left** (**[A..B]f.0**). For the other rows open **Search Setup** (**Y**) instead, choose the type and **[A..B]** (**ZL + R**), and go back.
    3. Check the line that describes the search, then press **X** (**Start Search**).

=== "Studio"

    In the **Search** tab, under **New target**: a name, type `f32`, mode `[A..B]f.0`, `1` in **A** and `10000` in **B**. Press **New**.

## 2. Say how it changed

Change the value in the game, then search again with one of these:

| What happened | Search |
|---|---|
| It went down | `--` |
| It went up | `++` |
| It did not change | `Same` |
| It changed, you cannot tell how | `Diff` |

=== "Breeze"

    Open **Search Setup** (**Y**) and use the right stick: **right** is `++`, **left** is `--`, **up** is **Same**, **down** is **Diff**. Go back, select your last file and press the right stick in (**Continue search**).

=== "Studio"

    In the target's row choose the mode and press **Step**.

**Mix them.** This order works well for health: get hit, `--`. Walk around without being hit, `Same`. Get hit, `--`. Heal, `++`. Wait, `Same`.

`Same` is the one people forget. Thousands of values go up and down all the time, and only `Same` throws those out. Do it after moving about for a few seconds.

As soon as you can guess the number, search for it instead: half a bar out of 100 is about 50, so `[A..B]` from 40 to 60.

## Better: come back to a state you know

`++` and `--` compare with the **last** search. Breeze and Studio can also compare with an **earlier** one, called **B**. That is much stronger when you can bring the game back to the same state: the bar is full again, the magazine is full again, you stand on the same spot.

Make your first search while the bar is **full**, and keep it as B. Then:

| Now | Search | Keeps |
|---|---|---|
| The bar is full again | `SAMEB` | Only what is exactly as it was when it was full |
| The bar is not full | `B--` | Only what is lower than when it was full |

Hurt, `B--`. Hurt a little more, `B--`. Healed to full, `SAMEB`. In a test program with four million numbers, those three searches left one: the right one.

=== "Breeze"

    1. Select the file from when the bar was full (your first one) and press **ZL + X** (**Select B**). It now shows **[B]**.
    2. Press **ZL + D-pad up** until the line that describes the search says **SAMEB**. For `B--`, press **ZL + D-pad left** until it says **B--**.
    3. Select your **last** file and press the right stick in (**Continue search**).

    Breeze forgets the mark after each search. Do step 1 again before the next one.

    !!! tip "Which file was it? Look at the picture"
        Breeze keeps every step as its own file, with a picture of the game from when it was made. Press **+** until the button says **CapturedScreen=1**. The picture of the selected file is then shown behind the list, so you can see in which one the bar was full.

=== "Studio"

    Studio keeps every step, with a picture of the game from when it was made. (Before Studio 0.30 it kept only the last one.)

    1. In the **Steps** list, pick the step where the bar was full. Its picture is below the list.
    2. Press **Use as B**. The box on the target's row now says, for example, `hp:1`: step 1 of `hp`.
    3. Choose the mode: `SAMEB` when the bar is full again, `B--` when it is not. Press **Step**.

!!! warning "Only if full is always the same number"
    After a level-up, or with other equipment, full health is a different number, and `SAMEB` throws the right one away. Start again after such a change.

A full memory copy cannot be B. Start from a range.

## The bar is about half full

"Less than before" also keeps a value that went from 100 to 1. If you can see how full the bar is, say so. This needs Breeze beta129.12 and Studio 0.30, or newer.

=== "Breeze"

    1. Press **ZL + D-pad left** until the line that describes the search says **Roughly**. The two numbers in it are percentages of the last value. 40 and 60 mean about half. If it shows other numbers, change them as below.
    2. Select your **last** file and press the right stick in (**Continue search**).

    To change the numbers press **Edit A** (right stick to the left) and **Edit B** (right stick to the right).

=== "Studio"

    Choose the mode **Roughly** on the target's row, type `50`, and press **Step**. `50` takes everything from 40 to 60. For a narrower range type `45-55`.

    Studio can also measure the bar for you:

    1. Press **Compare with now, measure a bar or a pie...** under the step's picture.
    2. Drag a box over the whole bar, its empty part too.
    3. Look at the big bars below. The yellow line must be where the filled part ends. If it is not, drag it there.
    4. Press **Use in Roughly**, close the window, and press **Step** before the bar moves.

    From Studio 0.32 it also measures a **pie**, a round or square icon that fills like the hand of a clock. Pick **pie** in that window and drag a box that just fits the icon. Older versions name the button **measure a bar...**.

    ![The Compare window: a step on the left, the game now on the right, and both bars measured below](../images/studio_compare_bar.jpg)

### Just read the bar: RoughlyB

Roughly compares with the **last** search. After two hits you have to work out "half of what was left". **RoughlyB** compares with a search you choose. Choose the one you made at a **full** bar, and the percentage is simply what the bar shows: a third left is 33, however often you were hit.

=== "Breeze"

    1. Select the file from the full bar and press **ZL + X** (**Select B**).
    2. Press **ZL + D-pad left** until it says **RoughlyB**. Set **A** and **B** around what you see: 28 and 38 for a third.
    3. Select your **last** file and press the right stick in (**Continue search**).

=== "Studio"

    1. Pick the step from the full bar and press **Use as B**.
    2. Choose the mode **RoughlyB** and type the percentage in the second box: `33`, or `28-38`.
    3. Press **Step**.

!!! note "One type at a time"
    Roughly reads one type of number. After `==*A` or `==**A`, use [Split by type](first-studio.md#when-there-are-several-to-find-split) in Studio first.

!!! note "Experience bars"
    An experience bar starts again at every level. Compare only within one level.

## 3. Test before you believe it

Without a number, wrong values survive by luck. Go on until you have fewer than 20 or so, then change them one at a time, as in [your first cheat](first-breeze.md#3-find-the-right-one). The right one moves the bar **and** does what it should: you really have that much health.

If nothing is left, your first guess was wrong. Take the next row of the table.

## The last resort: the full unknown search

Breeze and Studio can also start from nothing: they copy the game's whole memory to a file, and the next search compares every number with it.

| | How |
|---|---|
| Breeze | **memory dump** (left stick in), then **Search Setup** for the type and `--`, `++` or **Diff**, then **Continue search** |
| Studio | Mode `unknown` for the new target, then step it with `--`, `++` or `DIFF` |

We do not recommend it, above all on a Switch:

- **It is slow.** In one game on a Switch the copy took 107 seconds and the first comparison 81. A normal first search took 16.
- **It is big.** The file is as large as the memory the game uses, and that has to fit on the SD card.
- **It tells you little.** In that game 17 million values had changed. Starting from a range leaves most of them out from the beginning.

Use it only when every range failed. If you do, make the first comparison `--` or `++`, not `Diff`.

!!! tip "Only the memory near something you know"
    Breeze can copy just a small area. In the **Memory Explorer**, at an address that belongs to the character, press **X + L** (**Dump_area**). It takes 256 KB on each side, which is quick, and you can continue from that file in the same way.

!!! question "`++` or `Same` does not start?"
    They compare with an earlier search, so they cannot be the first one. Start with a range, then continue from its file.

<p class="checked">The searches were tried on a test program with pchost 0.9n; the buttons were checked against the source of Breeze beta129.12 and Studio 0.30. **Roughly** was tried through Studio's connection, not yet in Breeze's own Search screen. The times are from one game, Warhammer Survivors.</p>
