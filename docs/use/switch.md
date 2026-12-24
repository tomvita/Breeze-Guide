# Use cheats on a Switch

**You need:** [Breeze installed](../install/breeze.md) and your game running.

## Turn a cheat on

1. Start the game and load your save.
2. Open Breeze.
3. On the main menu, choose **Cheat Menu** (**R**).
4. If Breeze found cheats, they are in the left list. Move to one with the D-pad.
5. Press **X** (**Toggle Cheat**). A solid square ■ means on, a hollow one □ means off.
6. Press ++home++ twice to go back to the game.

![The Cheats screen with some cheats on](../images/cheatmove_04_loaded.jpg)

Turn the cheat off the same way.

!!! note "Some cheats take two presses to turn off"
    A cheat that changes the game's code goes from on, to off with its row in green, to fully off. Press **X** until the row is no longer green.

## The list is empty

Try these in order. All of them need the console to be online except the last.

1. **Download the cheat database**, once:
    1. Main menu > **Download** (**-**).
    2. **Check for cheat database update** (**+**). The button changes to install; press it again.
    3. Back in the Cheat Menu, press **Load from DB** (right stick to the right).
2. **Try other sources.** In **Download**, press **Get Cheat from url list** (**X**). Each press tries the next source.
3. **Try tomvita's cheats.** In **Download**, press **Get Latest Cheat from TomVita** (left stick click).
4. **Add a file yourself**, as below.

Still nothing? Most likely nobody has made cheats for your version yet. Check your Build ID in **Game Information** (**Y** on the main menu). If the game was just updated, see [After a game update](updates.md).

## Add a cheat file yourself

The file has to be named after your Build ID. Put it in either place:

| Place on the SD card | What happens |
|---|---|
| `/switch/breeze/cheats/<game>/<build id>.txt` | You load it in Breeze with **Load Cheats from file** (**Y**) |
| `/atmosphere/contents/<title id>/cheats/<build id>.txt` | Atmosphère loads it when the game starts, **with every cheat on** |

`<game>` is the game's name or its Title ID, depending on **Settings > Use titleid**.

Start with the first. It leaves the choice to you.

## Keep your cheats for next time

In the Cheat Menu:

- **Write Cheat to file** (right stick down) saves to Breeze's own folder. Load it again with **Y**.
- **Write Cheat to atm** (ZL + right stick down) saves for Atmosphère, which then loads the cheats without Breeze.

## Useful buttons

| Button | Key | What it does |
|---|---|---|
| Toggle Cheat | X | On or off |
| Add conditional key | Right stick click | [Make it work only while you hold a button](buttons.md) |
| Edit Cheat | L | Change its name or value |
| Edit Note | ZL + Plus | Write yourself a reminder |
| More > Turn off all Cheats | ZL + ZR + Plus, then X | Everything off, and the game's code put back |

## Change how much a cheat gives

1. In the Cheat Menu, select the cheat and press **L** (**Edit Cheat**).
2. Press right stick down (**Toggle Disassembly**) to read the lines in words. `dec:` shows the number.
3. Find the line with the value. Press **ZL + L** (**Edit u32**) for a whole number or **L** (**Edit f32**) for one with decimals.
4. Press **B** to save and go back.

If the new number does nothing or looks absurd, you picked the wrong kind of number. To undo, press **Y** (**Load Cheats from file**) in the Cheat Menu. On the Edit Cheat screen, **Y** is something else.
