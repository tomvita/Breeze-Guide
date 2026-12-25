# Your first cheat with Studio

We will find a number in a running game and turn it into a cheat, with the mouse. The example is 100 gold; use any number your game shows.

**You need:** [Studio installed and connected](../install/studio.md#connect-it), and a game with a saved game loaded.

## 1. Search for the number

1. Open the **Search** tab.
2. Under **New target**, type a **Name** (gold), choose the **Mode** `==*A` and put `100` in **A**.
3. Press **New**. Your target appears under **Targets** with the number of candidates.

`==*A` looks for 100 as a whole number and as one with decimals, so you need not know the type. For health or a timer choose `==**A`, which allows for rounding.

If nothing is left later on, start again with `==A` and **Type** `u16`, then `u8`: [these two are not included](index.md#any-type).

## 2. Change it and search again

1. In the game, spend or earn some gold. Now it is 80.
2. In the target's row, type `80` in the empty box and press **Enter**.
3. Repeat until fewer than 10 candidates are left. **Show** lists them. **Undo** goes back one step at a time.

![The Search tab after three searches: 100, 80 and 95 gold](../images/studio_02_search.jpg)

The **Steps** list on the left keeps every search you made, with a picture of the game at that moment. Click a step to see what was left then. (Before Studio 0.30, only the last step was kept.)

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

## When there are several to find: Split

Sometimes one search holds more than one thing you want. All your heroes had 100 health; now one has 50 and another 45. **Split** makes a target for each, so you search once instead of twice.

1. Pick the last step in the **Steps** list and press **Split...**
2. Choose the mode `==*A` (`==A` if you know the type) and type `50` in **A**. Studio fills in a name, such as `hp_50`. Press **Split off**.
3. The window stays open. Type `45` and press **Split off** again.

You now have two new targets, and the step you split is still there. If a guess was wrong, delete that target (**✕**) and split again.

**Split by type** does the same with the kinds of number `==*A` finds: one target each for `u32`, `f32` and `f64`. You need it before [Roughly](unknown.md#the-bar-is-about-half-full), which reads one type only.

!!! tip "In Breeze"
    There is no Split button, because you do not need one: every search makes a new file. Select the same file twice and continue it with 50, then with 45.

## Read what your cheat does

Select it in the **Cheats** tab. Under the code, **What it does** says each line in words, with the address it reaches right now. It is the quickest way to see why a cheat does nothing.

<p class="checked">Tried out with Breeze Studio 0.28 and a Switch game in an emulator, except step 5 (restarting the game). The search steps and Split were tried with 0.30. The picture of the Search tab shows example numbers.</p>
