# Fix a problem

Find what you see.

## There are no cheats

| Where | Check |
|---|---|
| Everywhere | Does the file's name match the game's **Build ID**? After an update it changes. |
| Switch | Work through [The list is empty](use/switch.md#the-list-is-empty). |
| Emulator, PC game | Is the file in the folder that emuhost or pchost prints when it starts? |
| PC game | Is it a PC cheat file? Its TID starts with `FC`. |

## A cheat is on but does nothing

1. **Does it need a button?** Look for one in its name.
2. **Are you in play?** Many cheats only work once a save is loaded.
3. **Does the number refresh?** Spend or earn a little.
4. **Does another cheat have to be on too?** Look for one named "master", "code cave" or `gmobj_`.
5. **Emulator, ASM cheat?** It needs [a recent enough emulator](install/emuhost.md#does-it-run-every-cheat).
6. **PC game?** The cheat stops when pchost closes. Is it still open?
7. **You made it yourself?** It may have worked until you restarted: [Make it last](make/pointers.md).

## The game crashes

1. Start the game without cheats. On a Switch, hold **L** while it starts, which stops Atmosphère from loading them.
2. Turn cheats on one at a time to find the one that does it.
3. Check that the file is for your Build ID.
4. If it crashes without cheats too, restore the save you backed up.

If a cheat in Atmosphère's folder crashes the game every time, remove it: Breeze > Cheat Menu > **More** > **Remove atm cheats**, or delete the file in `/atmosphere/contents/<title id>/cheats/`.

## I turned a cheat off and its effect stays

- **Gold, items:** normal. The value was changed and the game keeps it.
- **An ASM cheat in Breeze:** press **X** again until its row is no longer green.
- **Otherwise:** restart the game. If you saved with the effect, load an older save.

## Breeze on the Switch

| Problem | Fix |
|---|---|
| A button from this guide is missing | Load a fuller layout: **L + ZR**, then **Load layout** (**Y**) |
| Breeze says there is no game | Start the game first, then Breeze |
| **Gen2 Action** is missing | **Settings > Install gen2 fork**, then restart the console |
| Breeze closes when I press B too often | It no longer does. Update Breeze. |
| Searching finds nothing changed | Go back to the game between searches |

## Breezehand

| Problem | Fix |
|---|---|
| The overlay does not open | Check that nx-ovlloader and Ultrahand are installed, then restart the console |
| It does not open while Breeze is shown over the game | Press HOME to hide Breeze first |
| A cheat behaves differently than in Breeze | Update every overlay in the zip, not just one |

## emuhost and pchost

| Problem | Fix |
|---|---|
| emuhost finds no game | Is **Enable GDB stub** on in the emulator's Debug settings? Start the game first. |
| pchost cannot attach | If the game runs as administrator, run pchost as administrator |
| The cheat window does not show over the game | Use borderless or windowed mode, or keys |
| Cheats seem to work twice as strongly | They are on in two places. Use emuhost, the emulator's own list **or** the cheat VM module. |
| The game froze after I ended emuhost | It was ended from the Task Manager. Restart the game, and use ++ctrl+c++ next time. |

## Breeze Studio

| Problem | Fix |
|---|---|
| It does not start | Install Python 3 from python.org. On Linux also `python3-tk`. |
| It does not connect | See [If it does not connect](install/studio.md#if-it-does-not-connect) |
| A search or a watch finds nothing on a Switch | Breeze is shown, so the game is stopped. Hide it with the button at the top. |
| **Objects** is empty | Press **Build map** |
| It is very slow with a Switch | Update Breeze to beta129.10 or later |
| My new cheats are gone | They were not saved. Press **Save to SD** after making one. |

## Ask for help

**On a Switch, first try it on [the supported setup](start/supported.md)**: official Atmosphère started with fusee, no added sysmodules (Breeze's gen2 fork is fine), and a real Switch game. Other setups, and recompiled games, cannot be supported.

Ask on [Discord](https://discord.gg/bEFfp7MZUD). Say:

- which tool and which version,
- the game, its version and its Build ID,
- what you did, what you expected and what happened,
- on a Switch, that you tried the supported setup, with the file from Breeze > **Diagnostics** (**ZR + R**) > **Write to file** (**+**).
