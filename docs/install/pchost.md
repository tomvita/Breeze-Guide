# Install pchost

pchost runs cheats in Windows games.

**You need:** 64-bit Windows. The game can be 64-bit or, from pchost 0.9p, 32-bit.

!!! note "32-bit games"
    Searches, pointer chains, watches and code cheats work. Finding values [by name](../further/engines.md) does not. pchost writes "(32-bit)" behind such a game in its list.

## Install

1. Download `pchost_<version>.zip` from the [latest Breeze Studio release](https://github.com/tomvita/Breeze-Studio/releases/latest).
2. Unzip it into a folder of its own. Keep all its files together: `breeze_mono.dll` is needed for some Unity games.

## Start it

1. Start the game.
2. Start `pchost.exe`.
3. It lists the programs that have a window. Type your game's number and press ++enter++.

**You should now see** the path of the cheat file pchost is looking for, on a line that starts with `cheat file:`.

Keep pchost open while you play. The cheats stop when it closes.

!!! danger "Close pchost properly"
    Quit with ++ctrl+c++ or the window's X, not from the Task Manager. If a watch or a breakpoint is on, ending it that way crashes the game.

## If it cannot attach

If the game runs as administrator, run pchost as administrator too.

## Next

[Use cheats on a PC game](../use/pc.md)

<p class="checked">Checked against the documentation of pchost 0.9p.</p>
