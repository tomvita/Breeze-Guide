# GameMaker

Games exported with GameMaker's YoYo Compiler (YYC) keep the names of their variables. There is no map to build.

## A global variable

Money and progress are often global.

=== "Breeze"

    1. Main menu > **GameMaker**.
    2. Press **R** (**Filter**) and type part of a name, such as `gold`.

        ![The globals filtered by a word](../images/gmwalk_03_filter_health.jpg)

    3. Press **Y** (**Edit value**) to test it. Look at the game.
    4. Press **ZL + Plus** (**Make cheat**), set the **Value**, then **Make cheat**.

=== "Studio"

    1. **Objects** tab > **(global)**.
    2. Double-click a value to test it.
    3. Right-click > **Make cheat...**

## A variable of the player

Health and jump height usually belong to the player's object. That object is made anew in every room, so it needs an extra step.

=== "Breeze"

    1. Find the value with a [search](../make/first-breeze.md) and open it in **Memory Explorer** (right stick in).
    2. Press **ZL + ZR + Y** (**Class field**). Breeze opens the object the value belongs to.
    3. Press **ZL + Plus** (**Make cheat**), type the value to hold, and name it.
    4. Two cheats are added. The one named `gmobj_...` is a piece of code that has to be assembled once: select it, **Edit Cheat** (**L**), then **ZL + D-pad up** (**Add ASM**), then **B** to save. Do this again each time you add a cheat for another variable of the same object.
    5. Turn on `gmobj_...` first, then your cheat.

    ![Both cheats on](../images/gmwalk_14_cheats_on.jpg)

=== "Studio"

    1. **Objects** tab: pick the object, such as `obj_hero`. Or right-click a search candidate > **Field view**.
    2. Right-click a variable > **Make anchor: this object from main**. This adds two cheats that keep track of the object. Turn both on, and leave them on. [What an anchor is](../make/pointers.md#when-no-chain-lasts-an-anchor)
    3. Right-click the variable > **Make cheat...**

An object's cheat holds the value in **every** object of that kind. For the player there is one. For an enemy it is all of them.

## The value snaps back

The game probably works it out from another variable every frame. Look for a similar name. In one game `walksp` was made from `walksp2`, so that was the one to hold.

The full example: [GameMaker walkthrough](https://github.com/tomvita/Breeze-Beta/blob/master/docs/gamemaker%20walkthrough.md).
