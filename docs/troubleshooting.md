# Troubleshooting

## Nothing works at all

1. Give yourself the tag `convention.debug` and run `/reload`. After about a second, the chat must show `[Loaded ItemIO <version>]`.
2. If it doesn't, check the [installation](getting_started/installation.md): the tag `#minecraft:load` must contain `#load:_private/load`,
   and `#load:load` must contain `#itemio:load`.
3. Look for errors in the game log. A function with a syntax error is not loaded at all.

!!! note
    The functions of ItemIO do nothing during the first second after a `/reload`.

## My container ignores items

Look at the entity of the container: `#!mcfunction data get entity @n[tag=itemio.container]`

- **The entity is not at the center of the block.** This is the most common mistake. Summon it after
  `align xyz positioned ~.5 ~.5 ~.5`.
- **The tag `itemio.container.initialised` is missing.** `#itemio:calls/container/init` was not called as the entity, or
  the entity is not a marker, an item display, an item frame or an armor stand.
- **`data.itemio.ioconfig` is missing**, or doesn't list the slot.
- **The side is not allowed.** `allowed_side` is the face of the container: a hopper above it uses `top`, a hopper below it
  uses `bottom`.
- **The mode is reversed.** `"input"` means that items enter the container.
- **A filter refuses the item.** Remove `filters` to check.

If cables work but hoppers don't:

- **The tag `itemio.container.hopper` is missing.**
- **The items are dropped on top of the hopper.** The hoppers around a custom container
  [don't pick them up](known_limitations.md#hoppers-dont-pick-up-items-on-top-of-them). Put them in the hopper, or in a container above it.

## My servo moves nothing

Look at the data and the scores of the servo:

```mcfunction
data get entity @n[tag=itemio.servo]
scoreboard players get @n[tag=itemio.servo] itemio.math
scoreboard players get @n[tag=itemio.servo] itemio.servo.stack_limit
```

- **`itemio.servo.stack_limit` is 0.** Set it to at least 1, on extract **and** insert servos. With 0, custom containers receive nothing.
- **The servo is not connected**: its score `itemio.math` is 0. The item frame must be in the block of the cable, and the cable
  must have the tag `itemio.cable`.
- **It is attached to the wrong block.** The container must be behind the item frame. `data.itemio.target` shows the
  block and the side it uses.
- **The network has only one kind of servo.** It needs at least one `itemio.servo.extract` and one `itemio.servo.insert`.
- **It is waiting.** When an item finds no destination, the servo can wait [up to 10 seconds](networking/network.md#cooldown).

## My item frame disappears

An item frame breaks when it overlaps the hitbox of a block. Use a small block for the cables, like a conduit.

## A function call does nothing

- **It runs at the wrong position.** `input`, `output` and `transfer` run at the block of the container.
- **`#max_output_count` is not set.** `output` and `transfer` need it.
- **A value of a previous call is still there.** Remove `itemio:io filters` and `itemio:io input` if you don't use them.
- **The side is missing.** Use `"wireless"` to ignore the sides while you test.

Read the result just after the call:

```mcfunction
function #itemio:calls/output
tellraw @a ["Success: ", {score: {name: "#success_output", objective: "itemio.io"}}]
```

## Still stuck?

Open an [issue on GitHub](https://github.com/edayot/ItemIO/issues) with your version of Minecraft and ItemIO, and the function that
doesn't work.
