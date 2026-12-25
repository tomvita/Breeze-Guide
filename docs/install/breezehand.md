# Install Breezehand

Breezehand is an overlay for the Switch: a menu over the running game, for switching cheats without leaving it.

**You need:** Atmosphère, plus two other people's projects that make overlays work:

- [nx-ovlloader](https://github.com/ppkantorski/nx-ovlloader), which loads overlays
- [Ultrahand Overlay](https://github.com/ppkantorski/Ultrahand-Overlay), the menu you pick overlays from

!!! note
    These are extras on top of [the supported Switch setup](../start/supported.md#if-the-problem-is-in-breezehand). If something goes wrong, first check that Breeze works without them.

## Install

1. Install nx-ovlloader and Ultrahand if you do not have them, following their own pages.
2. Breeze's own zip already contains a copy of Breezehand. For the newest one, download `breezehand.zip` from the [latest Breezehand release](https://github.com/tomvita/Breezehand-Overlay/releases/latest).
3. Unzip it to the **root** of the SD card. The overlays go to `/switch/.overlays/`.
4. Restart the console.

## Open it

1. Start a game.
2. Hold **ZL + ZR** and press **D-pad down** (the default keys).
3. Choose **Breezehand**.

**You should now see** Breezehand's menu over the game, with the game's cheats in it.

## Let it download cheats (optional)

Breezehand comes with a list of sources, so there is nothing to set up. The first download copies `cheat_url_txt.template` in `/config/breezehand/` to `cheat_url_txt`.

To use other sources, edit `cheat_url_txt`: one address per line, each for the cheat file itself. `{TID}` stands for the game's Title ID and `{BID}` for its Build ID (`{bid}` is the Build ID in small letters).

## Update it

Unzip the new release over the old one. Replace **all** the overlays in the zip, not only `breezehand.ovl`.

!!! note "Making cheats? Leave overlays off"
    Overlays use memory that some games and Breeze's debugging tools need. Use Breeze alone while you make cheats.

## Next

[Use cheats with Breezehand](../use/breezehand.md)

<p class="checked">Checked against the source of Breezehand 0.10.6.</p>
