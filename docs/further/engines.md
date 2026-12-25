# Find values by name

Searching for a number works in every game. But many games are built with an engine that keeps the *names* of its values, so you can look up `Health` instead of guessing.

## Which engine is it?

- **Breeze:** main menu > **Game Information** (**Y**)
- **Studio:** the **Engine** tab

| Engine | What you can do | Page |
|---|---|---|
| Unity | Search names, list live objects, find the chain | [Unity](unity.md) |
| Unreal | Walk from the player, list the player's stats | [Unreal](unreal.md) |
| GameMaker | See every variable by name | [GameMaker](gamemaker.md) |
| Lua scripts | Browse the script's data by name | [Lua tools](https://github.com/tomvita/Breeze-Beta/blob/master/docs/lua.md) |
| Something else | [Search](../make/index.md), then [find the code](watch.md) | |

In Breeze these tools are on the main menu. If you do not see them, load the **Engine tools** layout: **L + ZR**, then **Load layout** (**Y**).

In Studio they are all in the **Objects** tab. They do not work with a 32-bit PC game.

## Three words

**Class**
:   A kind of thing, such as `Enemy`.

**Field**
:   A value it has, such as `hp`.

**Instance**
:   One of them that exists now. A level can have hundreds of enemies, each with its own `hp`. Finding the class is easy; picking the *right instance* is the real work.
