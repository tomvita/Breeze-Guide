# ASM cheats

An ASM cheat changes the game's own instructions. It acts at the exact moment the game does something, needs no pointer chain, and can do things a value cannot.

**You need:** the instruction to change. [Find the code](watch.md) shows how.

!!! warning "Back up your save, and expect crashes"
    A wrong instruction usually crashes the game. That is normal while you learn. Restarting the game undoes everything.

## The simplest one: do nothing

If one instruction takes your health away, replace it with `nop`, "no operation".

=== "Studio (Switch or emulator)"

    1. Open the instruction in the **Code** tab.
    2. Right-click > **Patch this instruction**.
    3. Pick a suggestion: subtract nothing, add instead, always true, always jump, `nop`.
    4. Turn the cheat on in the **Cheats** tab and test it.

    The cheat keeps the original instruction, so turning it off puts the game back.

=== "Breeze"

    1. In the Gen2 results, select the line and open it in the **ASM Explorer** (**X**).
    2. Press **ZL + B** (**Patch into cheat**) and type `nop`.
    3. Give the cheat a name.
    4. Turn it on in the Cheat Menu and test it, then save it.

    The cheat keeps the original instruction, so turning it off puts the game back. This needs Breeze beta129.02 or later.

## Add your own code: a hook

To do *more* than the game does, you need room. A **hook** replaces one instruction with a jump to unused space, the **cave**. Your code runs there, then jumps back.

This one gives you full health every time the game reads it. The game's line is `ldr s0, [x19, #0x20]`, health at +0x20, with the maximum at +0x24:

```asm
// read the maximum
ldr s0, [x19, #0x24]
// write it as health
str s0, [x19, #0x20]
// the game's own line
ldr s0, [x19, #0x20]
// back to the game
b code1+4
```

The offsets and registers are an example. Use the ones from your game.

=== "Studio (Switch or emulator)"

    1. In **Code**, right-click the instruction > **Hook here**.
    2. An editor opens with the game's own line and the jump back filled in. Write yours above them.
    3. The first lines say which registers you may use freely.
    4. Press **Check**, then **Add cheat**.
    5. Turn it on in **Cheats**, test it, then **Save to SD**.

=== "Studio (PC game)"

    1. In **Code**, right-click the instruction > **Make AOB hook**.
    2. It opens with the game's own instructions. Add yours. PC games use x86-64, not ARM.
    3. Press **Check**, then **Add cheat**.

    The cheat finds its place by searching for the bytes around it, so it often survives a small update.

=== "Breeze"

    1. In the **ASM Explorer**, press **ZL + Y** (**Add to Cheat**) on the instruction. A new cheat is added.
    2. Cheat Menu > select it > **Edit Cheat** (**L**) > **ZL + Y** (**Cheat composer**).
    3. **ZL + X** (**Original**) inserts the game's own line. Add yours, and end with `b code1+4`.
    4. **B** saves and goes back. Press **ZL + D-pad up** (**Add ASM**) to assemble it.
    5. **B** saves the cheat. Turn it on and test it.

    For a simple load or store, **ZL + D-pad left** (**Easy Template**) in an empty script writes the whole thing for you.

## Rules that prevent most crashes

1. **Keep the game's own line**, unless leaving it out is the point.
2. **Do not change registers the game still needs.** Use the ones Studio lists as free, or save them first.
3. **Use the right size.** `w0` and `s0` are 4 bytes, `x0` and `d0` are 8.
4. **Whole numbers and decimals are different.** Write 100.0 as a float to a float.
5. **Check who else uses the code**, as in [Find the code](watch.md#is-it-only-for-the-player).

More: [Advanced tutorial](https://github.com/tomvita/Breeze-Beta/blob/master/docs/advance_cheat_making_tutorial.md), [Code caves](https://github.com/tomvita/Breeze-Beta/blob/master/docs/code%20caves.md).
