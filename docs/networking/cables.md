# Cables

A cable is an entity at the center of a block, connected to the cables of the six blocks around it.

## Place a cable

1. Summon the entity at the center of the block. It can be an item display, a block display, a marker, an interaction,
   an armor stand or an item frame.
2. Add the tag `itemio.cable`.
3. Call `#!mcfunction function #itemio:calls/cables/init` as the entity.

```mcfunction
execute
    align xyz positioned ~.5 ~.5 ~.5
    summon item_display
    run function example:cable/place_entity:
        tag @s add example.cable
        tag @s add itemio.cable
        function #itemio:calls/cables/init
```

## Destroy a cable

Call `#!mcfunction function #itemio:calls/cables/destroy` **as and at** the entity, then kill it. ItemIO splits the network if
needed.

```mcfunction
execute
    as @e[tag=example.cable]
    at @s
    unless block ~ ~ ~ conduit
    run function example:cable/destroy:
        function #itemio:calls/cables/destroy
        kill @s
```

## Change the model

ItemIO calls the function tag `#itemio:event/cable_update` as the cable, each time its connections change.
The score `itemio.math` of the cable tells which sides are connected. It is the sum of these values:

| Side | Up | Down | North | South | West | East |
| --- | --- | --- | --- | --- | --- | --- |
| Value | 1 | 2 | 4 | 8 | 16 | 32 |

For example, a cable connected to the north and to the south has the score 12 (4 + 8). A cable connected on every side has the
score 63. A container connected with a servo counts as a connection.

With 64 models, the score directly gives the model to use.

### Example

<div class="grid" markdown>

![All the states of a cable](cables.gif)

This animation shows the 64 states of the cable of [TransportDuct](https://github.com/edayot/TransportDuct/). It was made with
[Isometric Renders](https://github.com/glisco03/isometric-renders).

</div>

This function writes the score of the cable in the custom model data of its item, to choose between 64 models:

```mcfunction
# example:update_cable, in the tag #itemio:event/cable_update
execute
    if entity @s[type=item_display,tag=example.cable]
    run function example:cable/update_model:
        data modify entity @s item.components."minecraft:custom_model_data".floats set value [0f]
        execute
            store result entity @s item.components."minecraft:custom_model_data".floats[0] float 1
            run scoreboard players get @s itemio.math
```

??? example "The models of TransportDuct, for Minecraft 1.21.3 and older"
    TransportDuct starts at `1430300` instead of 0. Its models are in
    [its repository](https://github.com/edayot/TransportDuct/tree/master/assets/transportduct/models/block/item_cable).
    Since Minecraft 1.21.4, `overrides` is replaced by the
    [item model definitions](https://minecraft.wiki/w/Items_model_definition).

    ```json title="assets/minecraft/models/item/structure_void.json"
    {% include "./cables.json" %}
    ```
