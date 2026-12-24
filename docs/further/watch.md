# Find the code

You found the value, but holding it is not enough: it snaps back, or it has no chain that lasts. Ask instead **which instruction changes it**. This is called a *watch*.

## Before you start

- **Switch:** Breeze needs its *gen2 fork*. **Settings > Install gen2 fork** (**-**), then restart the console.
- **Emulator or PC game:** nothing extra.

## Watch a value

=== "Breeze"

    1. Find the value and open it in **Memory Explorer**.
    2. Press **ZL + D-pad up** (**SetBreakPoint**). The Gen2 menu opens.
    3. Set **Write=1** and **Read=0** (**ZL + D-pad down** and **ZL + D-pad up** switch them), to see only what changes it.
    4. Press **R** (**Execute Watch**).
    5. Go back to the game and make the value change: take a hit, spend gold.

        ![A watch while the game runs](../images/02_gen2_live_watch.jpg)

    6. Open Breeze again and press **-** (**Gen2Detach**).

=== "Studio"

    1. Right-click the value in **Search** or **Memory** > **Watch this address**.
    2. In the **Watch** tab, choose `w` for writes and press **Watch**.
    3. Make the value change in the game.

    ![Who touches an address](../images/studio_06_watch_address.jpg)

## Read the result

Each line is an instruction that touched the value, and how often:

```
M+D8B72E8   str s10, [x19, #0x240]   n=54
```

- `M+D8B72E8` is where it is, counted from `main`.
- `str` stores: this line **writes** the value. `ldr` loads: it only reads.
- `[x19, #0x240]` is where: 0x240 after the start of the object in `x19`. That 0x240 is also the last step of a pointer chain.
- `n` is the count. A line with one hit for each time you took damage is the interesting one. A line that runs every frame is often the display.

On a PC game the code looks different: `mov [rbx+240], eax` writes, and the shown line is the one *after* the access.

## Is it only for the player?

The same code may handle every character. A cheat there would make your enemies immortal too.

Watch the **instruction** instead of the value: it lists every address the line touches. In Studio, select the line in the **Code** tab and press ++f8++. In Breeze, select the line in the **ASM Explorer** and press **L** (**Watch instruction**).

- **One address:** it is only for your value. Go on to [ASM cheats](asm.md).
- **Many:** look at who called it, or hook a line further up that only the player reaches.

## Stop the game at the exact moment

**Break and Trace** halts the game when the value is touched and shows every register, so you can go through the code step by step. It is in Breeze's Gen2 menu and in Studio's **Watch** tab. See the [Break and Trace guide](https://github.com/tomvita/Breeze-Beta/blob/master/docs/break_and_trace_guide.md).

!!! warning "Stop watches when you are done"
    A watch or breakpoint stays in the game until you remove it. In Studio, the **Set in the game** strip under the header lists them, with **Remove all**.
