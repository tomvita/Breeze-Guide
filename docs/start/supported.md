# The supported Switch setup

A Switch can be set up in countless ways, and any add-on can be what breaks a cheat, a game or Breeze. So there is **one** setup that gets support. It is small on purpose.

You may use Breeze on any other setup. But if something goes wrong there, try it on this one before you ask for help.

## The setup

| Part | Supported | Not supported |
|---|---|---|
| Starting the console | **Fusee**, started directly: inject `fusee.bin`, or let a modchip start it | Any other way, such as starting through hekate |
| Custom firmware | The **official Atmosphère**, newest release, unchanged | Other firmware, ready-made packs, changed copies of Atmosphère |
| Sysmodules | Only those inside Atmosphère. To make cheats, also Breeze's [**gen2 fork**](#the-gen2-fork) | Everything else, including overlays, FTP servers, HOME menu replacements and themes |
| Patches and mods | None | Extra patches, game mods, translations |
| Breeze | The newest `Breeze.zip` | Older versions, copies from other sites or packs |
| Game | A **real Switch game**, unchanged | [Recompiled and altered games](#real-switch-games-only) |

## The gen2 fork

This is Breeze's own version of one Atmosphère module. Whether you need it depends on what you do:

| You want to | Gen2 fork |
|---|---|
| Use cheats | Not needed |
| Make cheats with a search and pointers | Not needed |
| Make ASM cheats, or [find the code](../further/watch.md) that changes a value | **Needed**: Breeze's help for this does not work without it |

It is part of the supported setup, and on its own it is not known to cause problems. You do not have to remove it before asking for help.

Install it only from Breeze: **Settings > Install gen2 fork**, then restart the console the same way as before.

## Real Switch games only

Support is for games made for the Switch and released on it, exactly as released.

Not supported, even when it looks the same as the real one:

- **Switch 2 games made to run on a first Switch**, such as Pokémon Pokopia built with Ounce2NX or one of its many forks.
- Games recompiled, ported or rebuilt from another system.
- Copies somebody changed or repacked.

**Why?** With a converted Switch 2 game, the console starts a small launcher, and the launcher then loads the game. Atmosphère and Breeze see the launcher's Build ID and address instead of the game's, so ordinary cheat files do not fit. What you have also depends on which tool, which version of it and which settings were used, and new versions come out every few days. Nobody else can repeat your problem.

If you play one of these, ask the people who make the tool.

## Set it up

The safest way is a **second SD card**. Your usual card stays as it is.

!!! warning "Stay offline"
    If you normally use an emuMMC, it is on your usual card. With a new card the console starts from its own internal system instead. Turn on airplane mode first, and do not go online with it.

1. Format the new card as FAT32.
2. From the newest entry on the [official Atmosphère releases page](https://github.com/Atmosphere-NX/Atmosphere/releases), download **both** files: the `atmosphere-….zip` and `fusee.bin`.
3. Unzip the Atmosphère zip to the root of the card.
4. Unzip `Breeze.zip` to the root of the card: [Install Breeze](../install/breeze.md). Copy nothing else.
5. Start the console with fusee:
    - **Without a modchip** (early consoles only): put the card in, start the console in recovery mode (RCM), and inject `fusee.bin` from your PC or phone with the program you normally use.
    - **With a modchip:** most modchips start the file `payload.bin` in the root of the SD card. Copy `fusee.bin` there and name the copy `payload.bin`. Then put the card in and turn the console on. If your modchip works differently, follow its own instructions, but have it start `fusee.bin` itself.

**You should now see** the Atmosphère logo, then the normal HOME screen.

??? note "No second card? Clean the one you have"
    1. Copy the whole card to your PC first.
    2. In `/atmosphere/`, rename `contents` to `contents_off`, and do the same with `exefs_patches` and `kip_patches` if they are there. This turns off sysmodules, mods and patches. It also hides cheats kept in Atmosphère's folder; those in Breeze's own folder stay.
    3. Unzip the official Atmosphère and Breeze over the card.
    4. Start fusee as in step 5 above. With a modchip, this replaces the `payload.bin` you have now, so keep a copy of the old one. An emuMMC on this card keeps working.

    To go back, delete the new folders and give the old ones, and your old `payload.bin`, their names back. If your card came from a ready-made pack, use a second card instead: a pack can change other files too.

## Check it

1. Start the game, then open Breeze.
2. On the main menu press **ZR + R** (**Diagnostics**).
3. Find **Sysmodules** in the list. Only these may be there:
    - `420000000000012B`, marked **not running**. It is an FTP server that comes in `Breeze.zip` and stays off unless you turn it on. Leave it off.
    - `010000000000D609` (**dmnt.gen2**), if you installed the gen2 fork.
4. Now do again what went wrong, with only the cheat it is about turned on.

| Result | Meaning |
|---|---|
| The problem is gone | Something in your usual setup causes it. Put your extras back one at a time to find which. |
| The problem is still there | [Ask for help](../fix.md#ask-for-help), and send the Diagnostics file |

To save that file, press **+** (**Write to file**) on the Diagnostics screen. It is written to `/switch/Breeze/diagnostics.txt` on the SD card.

## If the problem is in Breezehand

Breezehand is an overlay, so it cannot run on the setup above. Get that setup working first, then add only what [Breezehand needs](../install/breezehand.md) and try again. Problems with other overlays belong to the people who make them.

<p class="checked">Checked against the source of Breeze beta129.11 and Atmosphère's documentation. The steps have not been tried on a console yet.</p>
