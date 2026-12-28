# Your first network

This tutorial connects two barrels with cables. The network takes one item per second from the first barrel and puts it
in the second one.

<figure markdown="span">
  ![Two barrels linked by two cables, with a servo on each barrel](../assets/renders/first_network.png){ width="560" }
  <figcaption markdown="span">From left to right: barrel, extract servo, two cables, insert servo, barrel.</figcaption>
</figure>

The four blocks are in a line towards the east: barrel, cable, cable, barrel. The two servos are item frames.
Each one is **in the block of a cable** and **attached to a barrel**.

!!! note
    ItemIO has no models: they come from your resource pack. In this tutorial, you will see conduits and item frames in the game. The image
    uses the models of [TechnicalUtils](https://github.com/edayot/technicalutils).

You need a datapack with [ItemIO installed](installation.md).

## Place the network

Run this function at the position of the first barrel:

=== "bolt"

    ```mcfunction
    # example:network/place
    setblock ~ ~ ~ barrel{Items:[{Slot:0b,id:"minecraft:diamond",count:16}]}
    setblock ~1 ~ ~ conduit[waterlogged=false]
    setblock ~2 ~ ~ conduit[waterlogged=false]
    setblock ~3 ~ ~ barrel

    # The cables: one entity at the center of each block
    execute
        positioned ~1 ~ ~ align xyz positioned ~.5 ~.5 ~.5
        summon item_display
        run function example:network/place_cable:
            tag @s add itemio.cable
            function #itemio:calls/cables/init
    execute
        positioned ~2 ~ ~ align xyz positioned ~.5 ~.5 ~.5
        summon item_display
        run function example:network/place_cable

    # The servos: item frames attached to the barrels
    # Facing 5 is east: the first barrel is behind the item frame
    summon item_frame ~1 ~ ~ {Facing:5b,Tags:["example.new_servo","itemio.servo","itemio.servo.extract"]}
    # Facing 4 is west: the second barrel is behind the item frame
    summon item_frame ~2 ~ ~ {Facing:4b,Tags:["example.new_servo","itemio.servo","itemio.servo.insert"]}

    execute
        as @e[type=item_frame,tag=example.new_servo]
        run function example:network/init_servo:
            tag @s remove example.new_servo
            scoreboard players set @s itemio.servo.stack_limit 1
            scoreboard players set @s itemio.servo.retry_limit 1
            function #itemio:calls/servos/init
    ```

=== "mcfunction"

    ```mcfunction title="data/example/function/network/place.mcfunction"
    setblock ~ ~ ~ barrel{Items:[{Slot:0b,id:"minecraft:diamond",count:16}]}
    setblock ~1 ~ ~ conduit[waterlogged=false]
    setblock ~2 ~ ~ conduit[waterlogged=false]
    setblock ~3 ~ ~ barrel

    # The cables: one entity at the center of each block
    execute positioned ~1 ~ ~ align xyz positioned ~.5 ~.5 ~.5 summon item_display run function example:network/place_cable
    execute positioned ~2 ~ ~ align xyz positioned ~.5 ~.5 ~.5 summon item_display run function example:network/place_cable

    # The servos: item frames attached to the barrels
    # Facing 5 is east: the first barrel is behind the item frame
    summon item_frame ~1 ~ ~ {Facing:5b,Tags:["example.new_servo","itemio.servo","itemio.servo.extract"]}
    # Facing 4 is west: the second barrel is behind the item frame
    summon item_frame ~2 ~ ~ {Facing:4b,Tags:["example.new_servo","itemio.servo","itemio.servo.insert"]}
    execute as @e[type=item_frame,tag=example.new_servo] run function example:network/init_servo
    ```

    ```mcfunction title="data/example/function/network/place_cable.mcfunction"
    tag @s add itemio.cable
    function #itemio:calls/cables/init
    ```

    ```mcfunction title="data/example/function/network/init_servo.mcfunction"
    tag @s remove example.new_servo
    scoreboard players set @s itemio.servo.stack_limit 1
    scoreboard players set @s itemio.servo.retry_limit 1
    function #itemio:calls/servos/init
    ```

The diamonds move to the second barrel, one per second.

## Go faster

Two scores control how much a servo moves each time its network is processed:

- `itemio.servo.stack_limit`: the number of items per transfer
- `itemio.servo.retry_limit`: the number of transfers

With `stack_limit` at 16 on both servos, the network of this tutorial moves the 16 diamonds in one go.

## Choose the items

Servos have [filters](../filters/index.md) too. To extract only diamonds, run this as the extract servo:

```mcfunction
data modify entity @s data.itemio.ioconfig.filters set value [{id:["minecraft:diamond"]}]
```

## Next steps

- [Cables](../networking/cables.md): change the model of a cable depending on its connections, and remove it.
- [Servos](../networking/servos.md): every option of the servos.
- [TransportDuct](https://github.com/edayot/TransportDuct): a complete datapack with cables and servos that players can craft.
