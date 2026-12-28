# Core concepts

ItemIO uses a few words in a precise way. Five minutes here will make every other page easier to read.

## Containers

A **container** is a block that holds items.

- **Vanilla containers** (chests, barrels, furnaces, shulker boxes...) work with ItemIO without any setup.
- **Custom containers** are blocks of your datapack. ItemIO recognises them by an entity at the center of the block,
  with the tag `itemio.container`.

A custom container describes its slots in a list called the **IOConfig**. For each slot, it says:

- if items can enter, leave, or both: the **mode**
- through which faces of the block: the **sides** (`north`, `south`, `east`, `west`, `top`, `bottom`)
- which items are accepted: the **filters**

## Networks

A **network** moves items between containers that don't touch each other. It is made of two kinds of entities:

- **Cables** connect to the cables next to them. All the connected cables form one network.
- **Servos** connect a cable to a container. An *extract* servo takes items from its container,
  an *insert* servo puts items in its container.

<figure markdown="span">
  ![Cables from the top of a barrel to the top of a furnace, and other cables from the bottom of the furnace to a drawer](../assets/renders/concepts.png){ width="560" }
  <figcaption markdown="span">Two networks. The first one takes the items of a barrel and puts them in the top of a furnace. The second one takes the results from the bottom of the furnace and puts them in a custom container, a drawer.</figcaption>
</figure>

In the images of this documentation, the cables and the servos are the ones of
[TechnicalUtils](https://github.com/edayot/technicalutils): extract servos are green, insert servos are beige. The drawers are the ones of
[SimpleDrawer](https://github.com/edayot/SimpleDrawer): custom containers that show their items on their front.

ItemIO moves the items. Your datapack provides the blocks: how they look, how players place and break them.

## Function calls

You can also move items yourself, without any network. The three main functions are:

| Function | What it does |
| --- | --- |
| [`#itemio:calls/input`](../function_calls/input.md) | Inserts an item in a container |
| [`#itemio:calls/output`](../function_calls/output.md) | Extracts an item from a container |
| [`#itemio:calls/transfer`](../function_calls/transfer.md) | Moves an item from a container to another one |

They work the same way with vanilla and custom containers.

## Reading the examples

The examples of this documentation use the syntax of [bolt](https://github.com/mcbeet/bolt), a plugin of the
[beet](https://mcbeet.dev) toolchain. It allows commands on several lines, and functions written inside other functions:

```mcfunction
execute
    as @e[tag=example.my_block]
    at @s
    run function example:my_block/tick:
        say I am inside example:my_block/tick
```

In a datapack written without beet, this is a one-line command and a second file:

```mcfunction
# where the example starts
execute as @e[tag=example.my_block] at @s run function example:my_block/tick

# data/example/function/my_block/tick.mcfunction
say I am inside example:my_block/tick
```

The examples also use objectives like `example.math`. Create them in the load function of your datapack:

```mcfunction
scoreboard objectives add example.math dummy
```

The two tutorials, [Your first container](basic_usage.md) and [Your first network](first_network.md), show both versions.

## Next step

[Install ItemIO](installation.md) in your datapack.
