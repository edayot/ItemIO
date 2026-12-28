# Your first container

This tutorial turns a barrel into a custom container with two usable slots:

- the first slot only accepts dirt, from the top
- the second slot is an output, emptied from the bottom

The other slots of the barrel can't be reached by hoppers or cables.

<figure markdown="span">
  ![A drawer with dirt and stone, a hopper, the barrel, another hopper, and a drawer with diamonds](../assets/renders/first_container.png){ width="240" }
  <figcaption markdown="span">The hopper above the barrel only inserts the dirt of the first drawer. The hopper below takes what is in the second slot, here diamonds.</figcaption>
</figure>

You need a datapack with [ItemIO installed](installation.md).

## Place the container

Run this function at the position of the block to place:

=== "bolt"

    ```mcfunction
    # example:my_block/place
    setblock ~ ~ ~ barrel

    # The entity must be at the center of the block
    execute
        align xyz positioned ~.5 ~.5 ~.5
        summon item_display
        run function example:my_block/place_entity:
            tag @s add example.my_block
            tag @s add itemio.container         # this entity is a container
            tag @s add itemio.container.hopper  # hoppers can use it

            data modify entity @s data.itemio.ioconfig set value [
                {
                    Slot: 0b,
                    mode: "input",
                    allowed_side: {top: 1b},
                    filters: [{id: ["minecraft:dirt"]}]
                },
                {
                    Slot: 1b,
                    mode: "output",
                    allowed_side: {bottom: 1b}
                }
            ]

            # Always last: ItemIO reads the tags now
            function #itemio:calls/container/init
    ```

=== "mcfunction"

    ```mcfunction title="data/example/function/my_block/place.mcfunction"
    setblock ~ ~ ~ barrel
    # The entity must be at the center of the block
    execute align xyz positioned ~.5 ~.5 ~.5 summon item_display run function example:my_block/place_entity
    ```

    ```mcfunction title="data/example/function/my_block/place_entity.mcfunction"
    tag @s add example.my_block
    # This entity is a container
    tag @s add itemio.container
    # Hoppers can use it
    tag @s add itemio.container.hopper
    data modify entity @s data.itemio.ioconfig set value [{Slot:0b,mode:"input",allowed_side:{top:1b},filters:[{id:["minecraft:dirt"]}]},{Slot:1b,mode:"output",allowed_side:{bottom:1b}}]
    # Always last: ItemIO reads the tags now
    function #itemio:calls/container/init
    ```

## Try it

1. Place a hopper above the barrel, facing down. Open it, and put dirt and stone in it.
   The dirt goes to the first slot, the stone stays in the hopper.
2. Place a hopper below the barrel and put any item in the second slot. The hopper takes it.

!!! note
    Don't drop the items on top of the hopper: the hoppers around a custom container
    [don't pick them up](../known_limitations.md#hoppers-dont-pick-up-items-on-top-of-them).

If nothing moves, see [Troubleshooting](../troubleshooting.md#my-container-ignores-items).

## Remove the container

When a player breaks the barrel, tell ItemIO and remove the entity. Run this every tick:

=== "bolt"

    ```mcfunction
    # example:tick
    execute
        as @e[type=item_display,tag=example.my_block]
        at @s
        unless block ~ ~ ~ barrel
        run function example:my_block/destroy:
            function #itemio:calls/container/destroy
            kill @s
    ```

=== "mcfunction"

    ```mcfunction title="data/example/function/tick.mcfunction"
    execute as @e[type=item_display,tag=example.my_block] at @s unless block ~ ~ ~ barrel run function example:my_block/destroy
    ```

    ```mcfunction title="data/example/function/my_block/destroy.mcfunction"
    function #itemio:calls/container/destroy
    kill @s
    ```

## Next steps

- [Containers](../containers/index.md): every tag and every field of the IOConfig.
- [Filters](../filters/index.md): accept items by tag, custom data or predicate.
- [Your first network](first_network.md): move items between two containers with cables.
