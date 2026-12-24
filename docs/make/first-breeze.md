# Your first cheat with Breeze

We will find a number in a game on the Switch and turn it into a cheat. The example is 100 gold; use any number your game shows.

**You need:** [Breeze](../install/breeze.md) and a game with a saved game loaded. Breeze's layout should be **Beginner maker** or fuller: press **L + ZR**, then **Load layout** (**Y**).

## 1. Search for the number

1. In the game, note the number: 100 gold.
2. Open Breeze and press **L** (**SearchManager**).
3. Choose **Simple Search**, type `100` and confirm.
4. When the text says **All Done**, press **X** (**End Search**).

**Simple Search** is the search `==*A`: Breeze looks for 100 stored as a whole number or as a decimal one, [so you need not know the type](index.md#any-type). For health or a timer, which games often round, use `==**A` instead: choose it in **Search Setup** (**Y**), go back, type the number with **Edit A** (right stick to the left) and press **X** (**Start Search**). The result is a file in the list, named `1`. It holds thousands of places, called *candidates*.

## 2. Change it and search again

1. Go back to the game and spend or earn some gold. Now it is 80.
2. Open Breeze again, at the same search.
3. Press the right stick to the left (**Edit A**) and type `80`.
4. With your last file selected, press the right stick in (**Continue search**).
5. At **All Done**, press **X** again. The new, smaller file is named `1(00)`, then `1(01)`, and is already selected.

!!! warning "Beta129.10 and older: leave the search with X, not B"
    From beta129.11 on, **B** says **Done** when the search has finished, and either button is right. Before that, **B** only pauses it. The next **Continue search** then shows the old search again instead of starting a new one. If that happens, press **X** and continue once more.

Repeat until **fewer than 10** candidates are left. It usually takes two to four rounds.

!!! warning "Do not change areas in between"
    A loading screen can move the value. If the count drops to 0, start again and stay in one place.

## 3. Find the right one

1. Press **L** (**Show Candidates**).
2. Select the first one, press **Y** (**Edit Memory**) and type something you will recognise, such as `777`.
3. Look at the game. Many games only refresh the number after it changes, so spend or earn a little.
4. Wrong one? Press **ZL + L** (**Revert**) to put the old value back, then try the next. The **Beginner maker** layout does not show this button, but the key works.

A place that changes the number for a moment and then snaps back is only a copy for the screen. Keep looking.

## 4. Try it as a cheat

1. On the right candidate press **+** (**Add Bookmark**) and give it a name.
2. Go back to the main menu and open **Bookmarks** (right stick up).
3. Select your bookmark and press **ZL + Y** (**Bookmark to Cheat**), then **A** to close the message. The cheat writes the amount the bookmark shows at that moment.
4. Open the **Cheat Menu** (**R** on the main menu). Your cheat is at the end of the list, switched off. Turn it on with **X**.
5. To keep it, press the right stick down (**Write Cheat to file**). Until you do, it is lost when the game closes.

To change the amount, press **L** (**Edit Cheat**) and [edit the value](../use/switch.md#change-how-much-a-cheat-gives).

**You should now see** the number go back to yours whenever the game changes it.

## 5. Will it work tomorrow?

Probably not yet. Restart the game and try. If the cheat does nothing now, the value moved, as most do. Turn the cheat off: it is writing to a place that belongs to something else.

[Make it last](pointers.md) fixes that.

## If the number does not turn up

| Try | How |
|---|---|
| The game stores it differently | Some games keep 100 as 1000, or 1 coin as 100 coppers. Try ×10 and ×100. |
| It is a small type | **Simple Search** and `==**A` leave out `u8` and `u16`. In **Search Setup** (**Y**) choose `==A`, then **More** > `u16`. Go back and press **X** (**Start Search**). Then the same with `u8`. |
| Search by change | **memory dump** (left stick in) first. Change the value in the game. Then **Search Setup** (**Y**), choose **++** (it went up) or **--** (it went down), and **Continue search**. |
| Too many left | In **Search Setup**, pick one type, such as `u32`, and continue. Or continue with **Same** after doing something that does not change the value. |
| Find it by name | [Unity](../further/unity.md), [Unreal](../further/unreal.md) and [GameMaker](../further/gamemaker.md) games name their values. |

<p class="checked">Tried out with Breeze beta129.09 in an emulator, not yet on a Switch. The last table is from the documentation, and **Done** on **B** (beta129.11) has not been tried in a running game.</p>
