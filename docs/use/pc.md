# Use cheats on a PC game

**You need:** [pchost](../install/pchost.md), and a cheat file made for the **PC version** of your game with pchost. Its first line has a TID that starts with `FC`. A Switch cheat file does not work on the PC version.

Some are in [MyNXCheats](https://github.com/tomvita/MyNXCheats).

## Put the cheat file in place

1. Start the game, then `pchost.exe`, and type the game's number.
2. Press ++ctrl+alt+c++ to show the cheat window.
3. Click **Open cheat folder** and copy the cheat file there. Keep its name.

The cheats appear in the window within a second.

## Turn cheats on

Every cheat starts **off**. What you turn on is remembered for the next time.

=== "Cheat window"

    Tick the cheats. ++ctrl+alt+c++ shows or hides the window. **Always on top** keeps it above a borderless game.

=== "Keys"

    Click a cheat's **Toggle** cell and press the key you want. **Auto keys** gives them F1, F2 and so on.

    In the game, a high beep means on and a low one means off.

=== "Controller"

    1. Hold **Select + Start**. The game pauses and the list appears over it.
    2. Up and down to move, **A** to switch a cheat, **X** to turn all off.
    3. **B** goes back to the game.

!!! tip "Nothing shows over the game?"
    In exclusive fullscreen the game hides every other window. Set it to borderless or windowed, or use keys.

## Cheats from Cheat Engine

Studio can bring in the code scripts of a Cheat Engine table: **Cheats** tab > **Import CE table**. It takes the scripts that search for the game's bytes (*AOB injection*). They are added switched off.

## The window has no cheats

The file's name has to match the one on pchost's `cheat file:` line. If it does not, your game is another version, or another shop's copy, and needs its own file.

Some cheats need a second file, `roots.txt`, beside the cheat file. If the author gave you one, copy both.
