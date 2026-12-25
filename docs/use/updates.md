# After a game update

A game update gives the game a new Build ID, and moves things around inside it. Your old cheats stop loading, and forcing them can crash the game.

Breeze on a Switch can move cheats to the new version for you, **if it saw the old version first**.

## Before you update

1. **Turn off automatic updates** for the game.
2. Have its cheats in Breeze's own folder: in the Cheat Menu, press **Write Cheat to file** (right stick down).
3. Start the game, load your save, then open Breeze.
4. Open **Game Information** (**Y** on the main menu) and press Up to reach the last two lines. Wait until they say the **code dump** is done and the **update kit** is written.

![The last two lines when everything is saved](../images/cheatmove_00_code_saved.jpg)

Closing Breeze or the game too early throws the unfinished copy away. It starts again next time.

!!! note "Unity games need one more thing"
    If the kit line asks for the function map, open **Unity > IL2CPP map** and press **Build / Abort** (**X**) once. Wait on that screen until it is done. It is built once per version.

Now you can update.

## Move the cheats

1. Start the updated game and **load your save**.
2. Open Breeze's **Cheat Menu**. Under the title it offers to move the cheats.

    ![Breeze offers to move the cheats](../images/cheatmove_01_offer.jpg)

3. Press **ZL + ZR + X** and wait. It takes from a few seconds to about half a minute.
4. Read the result.

    ![The result of a move](../images/cheatmove_03_result.jpg)

| Result | Meaning | Do this |
|---|---|---|
| moved | Every address was found | Use it |
| to check | Found, but one part could be wrong | Try it first, on its own, with a backup save |
| not moved | An address was not found | It is left out of the new file |

The reasons are in `cheat_update.txt` in the game's Breeze folder.

## You already updated

The move also works with an **update kit** someone else made, a file called `kit_<build id>.bin.gz`. Press **Get Latest Cheat from TomVita** in **Download**: it fetches a kit when there is one. Most games have none.

Otherwise, look for a cheat file for the new version, or [make the cheats again](../make/index.md).

## Emulator and PC games

- **Emulator:** the move is a Breeze feature on the Switch. Use a cheat file for the new Build ID.
- **PC games:** cheats that search for the game's code often survive a small update. The new version still needs the file under its new name.

Full details: [Moving cheats after a game update](https://github.com/tomvita/Breeze-Beta/blob/master/docs/cheat%20move%20guide.md).
