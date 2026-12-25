# Install emuhost

emuhost runs Switch cheats in a Switch emulator on your PC. It works beside an unchanged emulator of the yuzu family, such as Eden or Lichii.

**You need:** a Windows PC and an emulator that already runs your game.

## Install

1. Download `emuhost_<version>.zip` from the [latest Breeze Studio release](https://github.com/tomvita/Breeze-Studio/releases/latest).
2. Unzip it into a folder of its own.
3. In the emulator's settings, find **Debug** and turn on **Enable GDB stub**.

From now on a game waits at its logo until emuhost is running. To play without emuhost, turn the setting off again.

## Start it

1. Start the game in the emulator.
2. Start `emuhost.exe`.

**You should now see** a text window with the path of the cheat file emuhost is looking for. It ends like this:

```
atmosphere/contents/<title id>/cheats/<build id>.txt
```

Keep the window open while you play. The cheats stop when it closes.

!!! danger "Close emuhost properly"
    Quit with ++ctrl+c++ or the window's X. Ending it from the Task Manager can leave the game frozen.

## Does it run every cheat?

Cheats that change **values** work on any version of these emulators.

**ASM cheats**, which change the game's code, need an emulator that notices the change: Lichii, Eglantine from Performance build 7, or Eden newer than v0.2.1.

## Another way: the cheat VM module

There is also a module that runs inside the game, with its own menu and no extra program to keep open. It suits a device where emuhost cannot run, such as Android. See [its page](https://github.com/tomvita/MyNXCheats/blob/main/cheatvm-module/README.md).

Use **one** of the two. With both, every cheat runs twice.

## Next

[Use cheats on an emulator](../use/emulator.md)

<p class="checked">Checked against the documentation of emuhost 0.7m.</p>
