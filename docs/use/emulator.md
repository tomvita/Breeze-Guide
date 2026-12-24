# Use cheats on an emulator

**You need:** [emuhost](../install/emuhost.md), and a cheat file for your game's exact version. Switch cheat files work as they are.

## Put the cheat file in place

1. Start the game, then `emuhost.exe`.
2. emuhost prints the full path of the file it wants, ending in `atmosphere/contents/<title id>/cheats/<build id>.txt`.
3. Put your cheat file there, with exactly that name. Make the folders if they do not exist.

emuhost notices the file within a second. You do not need to restart anything.

## Turn cheats on

Every cheat starts **off**. What you turn on is remembered for the next time.

=== "Cheat window"

    Tick the cheats in emuhost's cheat window. ++ctrl+alt+c++ shows or hides it.

=== "Controller"

    1. Hold **Minus + Plus**. The game pauses and the list appears over it.
    2. Up and down to move, **A** to switch a cheat, **X** to turn all off.
    3. **B** goes back to the game.

=== "Breeze Studio"

    1. [Connect](../install/studio.md#connect-it) to `127.0.0.1`, code `1234`.
    2. In the **Cheats** tab, double-click a cheat.

    You can close Studio afterwards. Keep emuhost open.

## Run each cheat in one place only

Do not load the same cheats in the emulator's own cheat list, or with the cheat VM module, at the same time. They read the same file and would apply every cheat twice.

## A cheat does nothing

- **Is it for your version?** The file's name has to match the Build ID emuhost shows.
- **Is it an ASM cheat?** Those need [a recent enough emulator](../install/emuhost.md#does-it-run-every-cheat).
- **Does it wait for a button?** It is the button as the emulator maps it.

More in [Fix a problem](../fix.md).
