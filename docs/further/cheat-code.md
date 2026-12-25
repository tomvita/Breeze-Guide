# Reading cheat code

You rarely have to write cheat code by hand. Being able to read it helps you fix a cheat or change what it gives.

## A cheat file

```
[Move speed x2]
580F0000 0327D270
580F1000 000000A0
580F1000 00000020
400E0000 00000000 40400000
A4EF0200 000002D4
```

- `[ ]` is the name of a cheat you can turn on and off.
- `{ }` is the *master code*: it always runs. Other cheats may depend on it, so leave it in.
- The rest is code, in groups of 8 hex digits.

The program that runs cheats goes through the lines of every cheat that is on, many times a second. It has 16 places to keep a number, the *registers* `0` to `F`.

## The example, line by line

| Code | Meaning |
|---|---|
| `580F0000 0327D270` | F = the address kept at `main+327D270` |
| `580F1000 000000A0` | F = the address kept at F + A0 |
| `580F1000 00000020` | F = the address kept at F + 20 |
| `400E0000 00000000 40400000` | E = 3.0 |
| `A4EF0200 000002D4` | write 4 bytes of E to F + 2D4 |

So the first three lines are the pointer chain, the fourth is the value, and the last one writes it. **To change what the cheat gives, change the fourth line.**

## The lines you will see most

| Starts with | Does | Example |
|---|---|---|
| `0` | Writes a value at a fixed place | `04000000 00958D5C D503201F` |
| `1` | Goes on only if a value in memory matches | |
| `2` | Ends a condition | `20000000` |
| `4` | Puts a number in a register | `400E0000 00000000 00002710` |
| `5` | Reads memory into a register | `580F0000 0327D270` |
| `6` | Writes a number to the address in a register | |
| `8` | Goes on only while a button is held | `80000102` (ZL+B) |
| `9` | Arithmetic | |
| `A` | Writes a register to memory | `A4EF0200 000002D4` |

In lines that touch memory, the second digit is the size: `1`, `2`, `4` or `8` bytes.

### Buttons

For an `8` line, add up the buttons, in hex. ZL (`100`) and B (`2`) give `80000102`.

| | | | |
|---|---|---|---|
| A `1` | B `2` | X `4` | Y `8` |
| Left stick `10` | Right stick `20` | L `40` | R `80` |
| ZL `100` | ZR `200` | Plus `400` | Minus `800` |
| Left `1000` | Up `2000` | Right `4000` | Down `8000` |

A condition needs an end. Put `20000000` after the last line it covers.

## Types

| Type | What it holds | 100 looks like |
|---|---|---|
| `u8` | 0 to 255 | `64` |
| `u16` | 0 to 65,535 | `0064` |
| `u32` | 0 to about 4.29 billion | `00000064` |
| `s8`, `s16`, `s32` | the same sizes, with negative numbers | as above |
| `u64`, `s64` | 8 bytes, for very large numbers and for addresses | `00000000 00000064` |
| `f32`, `flt` | a number with decimals | `42C80000` |
| `f64`, `dbl` | the same with more precision | `40590000 00000000` |

If a cheat shows `42C80000`, it writes 100.0 as a decimal number, not a large whole one. You do not have to convert by hand: double-click the value in Studio's **Cheats** tab, and it shows every form.

## Let the tools read it

- **Breeze:** **Edit Cheat** (**L**), then right stick down (**Toggle Disassembly**). **ZR + D-pad right** (**Trace cheat**) goes through it and shows what each step reads, without changing the game.
- **Studio:** select the cheat. **What it does** explains each line.

The complete list of codes: [cheat code reference](https://github.com/tomvita/Breeze-Beta/blob/master/docs/cheats.md).
