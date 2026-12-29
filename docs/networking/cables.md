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

<div class="grid" markdown>

![Two barrels linked by five cables](../assets/renders/one_network.png)

![The same barrels and cables, without the cable in the middle](../assets/renders/two_networks.png)

</div>

When the cable in the middle is destroyed, there are two networks: the items can't go from one barrel to the other anymore.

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

<figure markdown="span">
  ![Animation of a cable that goes through its 64 states, with its connected sides and its score](../assets/renders/cable_states.webp){ width="300" }
  <figcaption markdown="span">The 64 states of the cable of [TechnicalUtils](https://github.com/edayot/technicalutils). One connection changes at each step.</figcaption>
</figure>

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

The cable needs an item that uses the item model below, which gives a model to each score. Give it this item **before** calling
`#itemio:calls/cables/init`, because this call already updates the model:

```mcfunction
item replace entity @s contents with minecraft:stone[minecraft:item_model="example:cable"]
```

??? example "The item model, with the models of TechnicalUtils"
    The 64 models are in
    [its repository](https://github.com/edayot/technicalutils/tree/master/src/assets/technicalutils/models/item_cable).

    ```json title="assets/example/items/cable.json"
    {% include "./cables.json" %}
    ```

!!! tip
    An item display turns its model by half a turn: what you draw on the south side of the model is on the north side in the game.
