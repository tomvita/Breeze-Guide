# How a cheat works

A game keeps its numbers in memory: health, gold, time left. A cheat changes one of those numbers, or the code that works it out.

## Two kinds of cheat

| | Value cheat | ASM cheat |
|---|---|---|
| Does | Writes a number to a place in memory, many times a second | Changes the game's own instructions |
| Example | "Health is 100" | "Taking damage does nothing" |
| Difficulty | Start here | Later |
| Weak spot | The place can move | An update can move the code |

## The steps are always the same

1. **Find** the value. Search for the number you see, change it in the game, search again, until one place is left.
2. **Test** it. Change that place and look at the game.
3. **Make it last.** Most values move when the game restarts. A [pointer chain](pointers.md) finds them again.
4. **Turn it into a cheat**, name it and save it.

For Unity, Unreal and GameMaker games, step 1 is often easier: [find the value by its name](../further/engines.md).

## Search without knowing the type { #any-type }

A game can store 100 as a whole number or as one with decimals, and the screen does not tell you which. Two searches try the common ways at once, so start with them:

| Search | Finds | Use it when |
|---|---|---|
| `==*A` | A as `u32`, `f32` or `f64` | You see the exact number: gold, ammo |
| `==**A` | The same, and decimals up to 1 away | The game may round: it shows 80, memory holds 79.6. Health, energy, timers |

One search instead of three, and no wrong guess to start over from. Keep the same search for the next rounds.

**They leave out `u8` and `u16`**, the smallest whole numbers. Trying those too would bring far too many hits, above all on a Switch. So when nothing is left:

1. Start a new search with `==A` and type `u16` (numbers up to 65,535).
2. Still nothing? Try `u8` (numbers up to 255).

Small counts are the likely ones: lives, keys, levels, item counts.

## Pick an easy first target

Good first targets are whole numbers you can see and change at will: gold, ammo, potions.

Leave these for later:

- **A bar without a number.** You have to search for "went up" and "went down": [When the game shows no number](unknown.md).
- **Position, speed, jump height.** Numbers with decimals that are not shown.
- **Anything online.** The real value is on a server, where a cheat cannot reach it. It is also [not fair play](../start/safety.md).

## Which tool?

| You play on | Use |
|---|---|
| Switch, no PC nearby | [Breeze](first-breeze.md) |
| Switch, with a PC | [Breeze](first-breeze.md) for the search, [Studio](../install/studio.md) for reading and editing |
| Emulator or PC game | [Studio](first-studio.md) |
