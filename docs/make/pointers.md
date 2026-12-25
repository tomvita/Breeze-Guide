# Make it last

A cheat that works today and not tomorrow writes to a fixed address, and the value has moved. This page fixes that.

## Why values move

The game asks for memory when it needs it: when it starts, when a level loads, when you load a save. It gets another place each time.

But the game has to find its own values too. It keeps the address of the player somewhere, and the address of *that* somewhere else, back to a spot in `main` that never changes. A **pointer chain** follows the same path:

```
main + 0x327D270   holds the address of A
A    + 0xA0        holds the address of B
B    + 0x20        holds the address of the player
player + 0x2D4     is the value
```

Written short: `[[[main+327D270]+A0]+20]+2D4`. The brackets mean "the address kept at".

## Try the easy way first

| Engine | How |
|---|---|
| Unity | Breeze or Studio finds the chain through the game's own fields: [Unity](../further/unity.md) |
| Unreal | A chain from the world to the player is always there: [Unreal](../further/unreal.md) |
| GameMaker | Global variables come with a chain: [GameMaker](../further/gamemaker.md) |

**Game Information** in Breeze, or the **Engine** tab in Studio, says which engine a game uses.

## Search for pointers

=== "Breeze"

    1. Find the value and bookmark it, as in [Your first cheat](first-breeze.md).
    2. In **Bookmarks**, select it and press **ZL + X** (**Pointer Search**).
    3. Press **R** (**next depth**). Breeze finds what points near the value.
    4. Press **R** again to go one step further back, and so on.
    5. When a path reaches `main`, Breeze adds a bookmark with the whole chain. Stop when you have a few.

    If nothing reaches `main`:

    - **search_range** is how far a value may be from the start of its object. For Unity and Unreal use `2000` to `10000` (hex).
    - **num_offsets** is how many pointers to follow from each place. `1` suits Unity and Unreal and saves memory.

=== "Studio (emulator or PC game)"

    1. In **Memory**, right-click the value > **Find pointer chains to here...**
    2. Press **Scan** in the **Pointers** tab.

    No chains? Raise **depth** by one, or **max offset**, and scan again.

## Test the chains

**A chain you just found is only a guess.** Many work once by luck.

1. Restart the game and load your save.
2. Look at each chain. Does it still show the right value?
3. Throw out the ones that do not.
4. Do it again after changing level, and again after a second restart.

In Breeze, **ZL + Minus** (**Perform Clean up**) in Bookmarks removes the ones that lead nowhere. In Studio, use **Keep only chains to here**.

A shorter chain is not a better one. The one that survives is.

## When no chain lasts: an anchor

A chain needs a fixed place in `main` to start from. Some objects have none: every chain you find breaks when the game restarts or the room changes.

An **anchor** makes that starting place. It is a small [code cheat](../further/asm.md#add-your-own-code-a-hook) on code of the game that uses the object. Each time that code runs, the anchor writes the object's address in a fixed, unused place in `main`. Your chain then starts there:

```
main + 0x3302EA0   the anchor keeps the object's address here
```

**Keep the anchor on** while you use the cheats that start from it. Without it they do nothing, or follow an old address.

- **GameMaker:** Studio writes it for you, with **Make anchor**. Breeze does it another way: its `gmobj_...` cheat sets the value itself, so it needs no chain. See [a variable of the player](../further/gamemaker.md#a-variable-of-the-player).
- **Other games:** you write the hook yourself, at an instruction that has the object's address in a register. [Find what touches the value](../further/watch.md) shows you such instructions.

!!! warning "When the object is gone"
    The address the anchor kept is then an old one, and a cheat that still writes there can crash the game. Studio's **Make anchor** adds a second cheat, `[anchor ... clear]`, that empties the place each time. Leave it on, and last in the list. If you write the hook yourself, you need to do the same.

## Turn it into a cheat

=== "Breeze"

    In **Bookmarks**, select the chain and press **ZL + Y** (**Bookmark to Cheat**).

    For more choice, open the bookmark in **Memory Explorer** (right stick in) and press **ZL + D-pad down** (**Make cheat**):

    ![The Make cheat screen](../images/makecheat_02_make_cheat_one_value.jpg)

    | Write mode | The cheat | Good for |
    |---|---|---|
    | Always | writes the value every time | ammo, gold |
    | Where above | writes only if it is higher | enemies die in one hit |
    | Where below | writes only if it is lower | health never under 50 |
    | Copy | writes another field's value | health = maximum health |

=== "Studio"

    Pick the chain and press **Make cheat**, as in [Your first cheat with Studio](first-studio.md#6-make-the-cheat).

## The same value in every enemy

When the chain goes through a list, such as all enemies, Breeze's **Make cheat** screen can write to every entry. Put the cursor on the entry of the list before you open it. It then shows every place it would write, so you can check first.

![A cheat that goes through a list of enemies](../images/makecheat_11_loop_elements_above.jpg)

More: [Make cheat](https://github.com/tomvita/Breeze-Beta/blob/master/docs/make%20cheat.md) and the [pointer search guide](https://github.com/tomvita/Breeze-Beta/blob/master/docs/pointer_search_guide.md).
