# Words you will meet

You can start without knowing these. Come back when one of them stops you.

## For using cheats

**Title ID (TID)**
:   The game's number, such as `0100CAA026246000`. The same for every version of the game. For a PC game, pchost makes one up that starts with `FC`.

**Build ID (BID)**
:   The number of one exact version of the game. **A cheat file is made for one Build ID.** When the game updates, the Build ID changes and the old file no longer loads. This is the most common reason for "no cheats".

**Cheat file**
:   A text file named after the Build ID, such as `83621B313B2FB3C8.txt`, that holds a game's cheats.

**Atmosphère (atm, AMS)**
:   The custom firmware on the Switch. It has the part that runs cheats.

**Conditional key**
:   A button you hold to make a cheat work, for example ZL+B for a high jump.

**Overlay**
:   A menu drawn over the running game.

**Host**
:   The program Studio talks to: Breeze, emuhost or pchost.

## For making cheats

**Address**
:   Where a value is in memory. Health is at some address, gold at another.

**main**
:   The game's own program in memory. It moves as one block each time the game starts, so `main+1234` stays right.

**Heap**
:   Memory the game hands out while it runs. Most values are here, at a new address each time.

**Type**
:   How a number is stored. `u32` is a whole number, `f32` (or `flt`) has decimals. The full list is in [Reading cheat code](../further/cheat-code.md#types).

**Candidate**
:   An address a search found that might be the one you want.

**Bookmark**
:   An address or pointer chain you saved with a name.

**Pointer chain**
:   Directions from `main` to a value that has no fixed place. See [Make it last](../make/pointers.md).

**Watch**
:   Asking which of the game's instructions read or write an address.

**ASM cheat, hook, code cave**
:   A cheat that changes the game's code. The *hook* is the changed instruction; the *cave* is unused space where the new code goes. See [ASM cheats](../further/asm.md).
