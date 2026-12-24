# How to report a problem

This guide and its [report forms](https://github.com/tomvita/Breeze-Guide/issues/new/choose) are the one place for help with Breeze, Breezehand, emuhost, pchost and Breeze Studio. You need a free GitHub account.

## Before you report

1. **Update the tool** and try again. Your problem may already be fixed.
2. Look in [Fix a problem](fix.md).
3. **On a Switch**, try it on [the supported setup](start/supported.md).
4. Turn off every cheat except the one it is about.
5. Do it once more and write down each step.

## Choose a form

| You have | Form |
|---|---|
| A tool that does not do what it should | [Something does not work](https://github.com/tomvita/Breeze-Guide/issues/new?template=1-problem.yml) |
| A question | [How do I ...?](https://github.com/tomvita/Breeze-Guide/issues/new?template=2-question.yml) |
| A page here that is wrong or unclear | [The guide is wrong or unclear](https://github.com/tomvita/Breeze-Guide/issues/new?template=3-guide.yml) |
| A game you want a cheat for | [MyNXCheats](https://github.com/tomvita/MyNXCheats/issues), not here |

One problem per report, please.

## What to send

We most likely do not have your game, so your report is all we can work with.

| It is about | Send |
|---|---|
| **Anything** | The exact version of the tool; the game, its version and its Build ID; every step; the message word for word |
| **Breeze or Breezehand** | `/switch/Breeze/diagnostics.txt`: open **Diagnostics** (**ZR + R** on the main menu) and press **+** (**Write to file**) |
| **A crash on a Switch** | Also the newest file in `/atmosphere/crash_reports/` |
| **emuhost** | The text in its window, and the emulator's name and version |
| **pchost** | The text in its window, and where you got the game (Steam, GOG or other) |
| **Breeze Studio** | What it is connected to, and a picture of the whole window |
| **A cheat** | The cheat file, and which cheat in it |
| **An update kit or a Unity map** | A picture of the last lines in **Game Information**, and the message when you press **Build** |

**Good:** "Breeze beta129.11, Overcooked! 2 1.0.0, Build ID A9C2FE9E764D064E. Unity > IL2CPP map > Build says: Klass search found no candidates (from 0 raw). Every time."

**Not enough:** "The kit does not work."

!!! warning "Everybody can read your report"
    Do not post game files, game code, keys, passwords or anything private. That includes update kits, code dumps and saves, unless we ask for one.

## What to expect

- **We can often help** when the message or the files show the cause, or when the same thing happens in other games.
- **We often cannot help** when a problem shows only in one game that we do not have. Update kits and Unity maps are the usual case: each game is built differently, and without the game there may be nothing to go on. Report it anyway: a detail may point to the cause, or somebody else may have the game.
- **We cannot help** with [recompiled or converted games](start/supported.md#real-switch-games-only), or with a Switch problem that goes away on the supported setup.

We may ask you to try something and tell us the result. A report without an answer to our question may be closed. You can always write again.
