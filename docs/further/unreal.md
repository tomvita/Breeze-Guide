# Unreal

Every Unreal game has the same path from the world to the player. Start there and walk to the value.

Load a save first, so that the player exists.

## The player's stats

Many Unreal games keep health, ammo, money and speed in one system, called *GAS*. If yours does, this is the quickest way to a cheat.

=== "Breeze"

    1. Main menu > **Unreal** (**ZL + R**) > **Attributes (GAS)** (**Y**).
    2. Put the cursor on a stat, such as `Health`.
    3. Press **ZL + Plus** (**Make cheat**).

    If the stat has a maximum, the cheat keeps it at the maximum. If not, it holds the value there now, so set it first with **ZR + Y** (**Edit value**).

=== "Studio"

    1. **Objects** tab > **(attributes, GAS)** at the top of the list.
    2. Select one or more stats, right-click > **Make cheats (attributes)...**
    3. Choose what each does: fill to its maximum, or set a value.
    4. **Add all to the game's cheats**, then **Try them**. Studio turns each on for a second and says PASS or FAIL.

If the list is empty, the game does not use this system. Go on below.

## Walk from the player

In Studio, the **Objects** tab opens on **(engine route)**.

![The engine route](../images/studio_walk_01_route.jpg)

1. Double-click **AcknowledgedPawn**, the player's character. **CharacterMovement** holds speed and jumping.
2. Double-click a pointer to go into it. **Back** returns.
3. Double-click a value to change it, and look at the game.
4. Right-click the right one > **Make cheat...**. Everything you reach this way already has a chain.

![Making a cheat from a value](../images/studio_walk_04_makecheat.jpg)

In Breeze, the same route is under **Unreal > UWorld Explorer** (**L**).

## Look it up by name

Money and unlocks are often not on the player.

1. In Studio's **Objects** tab, type a word in **has field**, such as `coin`.
2. Pick a class, then its live object.
3. Right-click it > **Find chain to this object**, and open the chain it finds.
4. Right-click the value > **Make cheat...**

![The chains Studio found](../images/studio_walk_06_chains.jpg)

!!! tip "The same value in two places?"
    Change each by hand and see which one the game obeys. In one game the walking speed was in both the movement component and the player's stats, and only the first did anything.

The full example these pictures come from: [Studio walkthrough with an Unreal game](https://github.com/tomvita/Breeze-Beta/blob/master/docs/breeze_studio_cheat_walkthrough.md).
