# Your first cheat with Studio

We will find a number in a running game and turn it into a cheat, with the mouse. The example is 100 gold; use any number your game shows.

**You need:** [Studio installed and connected](../install/studio.md#connect-it), and a game with a saved game loaded.

## 1. Search for the number

1. Open the **Search** tab.
2. Under **New target**, type a **Name** (gold), choose the **Mode** `==*A` and put `100` in **A**.
3. Press **New**. Your target appears under **Targets** with the number of candidates.

![The Search tab](../images/studio_02_search.jpg)

`==*A` looks for 100 as a whole number and as one with decimals, so you need not know the type. For health or a timer choose `==**A`, which allows for rounding.

If nothing is left later on, start again with `==A` and **Type** `u16`, then `u8`: [these two are not included](index.md#any-type).

## 2. Change it and search again

1. In the game, spend or earn some gold. Now it is 80.
2. In the target's row, type `80` in the empty box and press **Enter**.
3. Repeat until fewer than 10 candidates are left. **Show** lists them. **Undo** takes back the last step.

!!! note "Studio 0.28 and older"
    Choose `==*A` in the row's first box each time, type `80` in the next and press **Step**. Without a mode, **Step** does nothing. There is no **type** column: these versions show every candidate as `u32`. A huge number such as `1120403456` where you expect 100 is an `f32`. Choose `f32` in **show as** before you press **Set**.

!!! note "On a Switch"
    The game stands still while Breeze is shown. Press the button at the top of Studio to hide Breeze before you play on.

## 3. Find the right one

1. Pick a candidate, type `777` beside **selected**, and press **Set**. The **type** column says how this one is stored; remember it for the cheat.
2. Look at the game. Spend or earn a little if the number does not refresh.
3. Press **Revert** to put the old value back. Wrong one? Try the next.

## 4. Find the way to it

The value will move when the game restarts, so the cheat needs a *pointer chain*: directions from the game's main program to the value.

=== "Emulator or PC game"

    1. Right-click the candidate > **Find pointer chains to here...**
    2. Open the **Pointers** tab. The address is filled in. Press **Scan** with the numbers as they are.

    You usually get many chains, often thousands. The next step finds out which are real.

=== "Switch"

    The scan does not work on a Switch yet. Use one of these:

    - A **Unity or Unreal** game: right-click the candidate > **Field view**, then right-click the value > **Find chain to this object**.
    - Any game: [search for the pointer in Breeze](pointers.md).

## 5. Keep only the chains that last

1. Restart the game and load your save. Restart emuhost or pchost too if it closed, and connect again.
2. In the **Pointers** tab, choose the candidate's type, type the value the game shows now and press **Find target by chains**. Studio works out where the value is now.
3. Press **Keep only chains to here**.
4. Do this once or twice more.

## 6. Make the cheat

1. Pick a chain that is left and press **Make cheat**.
2. Type a **Name**, choose the candidate's **Type**, and type the **Value** it should write.
3. **When turned off, write** is ticked: turning the cheat off puts back the value the game holds right now. Untick it if you do not want that.
4. Press **Add to the game's cheats (off)**.
5. In the **Cheats** tab, double-click it to turn it on. Check the game.
6. Press **Save to SD** below the list. Until you do, the cheat is lost when the game closes.

**You should now see** the number stay at your value, also after a restart.

## Read what your cheat does

Select it in the **Cheats** tab. Under the code, **What it does** says each line in words, with the address it reaches right now. It is the quickest way to see why a cheat does nothing.

<p class="checked">Tried out with Breeze Studio 0.28 and a Switch game in an emulator, except step 5 (restarting the game). The search steps were tried with 0.29. Some pictures show an older version.</p>
