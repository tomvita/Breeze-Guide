# Unity

Unity games on the Switch keep the names of their classes and fields. This page finds money by its name and makes a cheat that lasts.

## Build the maps, once per game version

=== "Breeze"

    1. Main menu > **Unity** (**ZL + L**) > **IL2CPP map** (**X**).
    2. Press **Build / Abort** (**X**) once and wait until it is complete. A second press stops it.
    3. Press **Y** (**Build field map**) and wait again.

    It can take a few minutes, and the screen may stand still for part of it. The Unity menu says **Maps ready** when both are done.

=== "Studio"

    Open **Objects**. If the status line says something is missing, press **Build map**.

## Find the field

=== "Breeze"

    In the Unity menu:

    - **Usual suspects** (**Y**) lists names with words like money, hp and energy.
    - **Search maps** (**R**) searches for any part of a name. Several words narrow it down.

=== "Studio"

    - Type in the class filter, or
    - type a field's name in **has field** to list the classes that have one.

## Pick the right object

Select the field and press **Open** (**X**) in Breeze, or **Instances** in Studio. You get every live object of that class with its value.

If there are many, narrow them by value:

=== "Breeze"

    1. Press **+** (**Save candidates**).
    2. In **SearchManager**, select the new `unity_...` file and **Continue search** with the number you see in the game. Press **X** when it says **All Done**.
    3. Change the number in the game and continue again, until one or two are left.
    4. **Show Candidates**, and select the one that is left.

=== "Studio"

    On the Instances page, use **find value** with the number you see in the game. Change it in the game and do it again.

## Find the chain and make the cheat

=== "Breeze"

    1. Press **ZR + Y** (**Find chain**) on the candidate.
    2. You get a path in words, such as `MainGame.PlayerData > res > resValues[0]`.
    3. Set the value you want first, in **Field view**. The cheat writes the value the field has at that moment.
    4. Press **X** (**Make cheat**) and name it.
    5. Turn it on in the Cheat Menu, and save it.

=== "Studio"

    1. Right-click the value > **Find chain to this object**.
    2. Right-click the chain > **Make cheat...** and set the value.
    3. Turn it on in the **Cheats** tab, then **Save to SD**.

    The value can also be another field: `= maxHp` keeps health at its maximum.

## When it does not work

| What happens | Try |
|---|---|
| No chain is found | It may be another object with the same number, such as a price. Check its name. Otherwise use the [pointer search](../make/pointers.md). |
| "Class not loaded yet" | Play on a little, then build the field map again. |
| The value snaps back | The game works it out again from something else. Look for that field, or [change the code](asm.md). |

A full example with a real game: [Unity menu walkthrough](https://github.com/tomvita/Breeze-Beta/blob/master/docs/unity_menu_walkthrough.md).
