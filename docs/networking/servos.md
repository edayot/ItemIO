# Servos

A servo links a network to a container. It is an item frame **in the block of a cable** and **attached to a container**.

## Place a servo

1. Summon an `item_frame` or a `glow_item_frame` in the block of the cable, with the container behind it.
   The container can be vanilla or [custom](../containers/index.md).
2. Add the tag `itemio.servo`, and the tag of its role:
    - `itemio.servo.extract`: takes items from the container
    - `itemio.servo.insert`: puts items in the container
3. Set its [scores](#scores).
4. Call `#!mcfunction function #itemio:calls/servos/init` as the item frame.

[Your first network](../getting_started/first_network.md) is a complete example.

The side used by the servo is the face of the container it is attached to. It must be allowed by the
[IOConfig](../containers/index.md#ioconfig-data-structure) of a custom container.

## Destroy a servo

Call `#!mcfunction function #itemio:calls/servos/destroy` as the item frame, then kill it.

## Scores

| Score | Description |
| --- | --- |
| `itemio.servo.stack_limit` | The maximum number of items per transfer, up to 64. |
| `itemio.servo.retry_limit` | The maximum number of transfers each time the network is processed. The servo stops at the first transfer that fails. Only used by extract servos. |

!!! warning "Always set `stack_limit`"
    In ItemIO 2.0.0 and 2.0.1, a servo without this score has a limit of 0. The network then moves nothing to custom containers, and
    one item at a time to vanilla ones.

The limit of both servos applies: when one allows 16 items and the other 4, a transfer moves 4 items.

## Configuration

A servo reads its configuration in `data.itemio.ioconfig`. Both fields are optional.

| Field | Description |
| --- | --- |
| `filters` | The [filters](../filters/index.md) of the items that can be moved. |
| `items` | A list of exact items. An item must be identical to one of them, ignoring the count. |

Set only one of them. When both are set, an extract servo uses `items` and an insert servo uses `filters`.

```mcfunction
data modify entity @s data.itemio.ioconfig set value {filters: [{id: ["minecraft:diamond"]}]}
```

??? note "Location used before 2.0.0"
    When `data.itemio.ioconfig` doesn't exist, the configuration is read from the item of the item frame:
    `Item.components."minecraft:custom_data".itemio.ioconfig`.

ItemIO also stores the position and the side of the container in `data.itemio.target`. Don't modify it.

## Change the model

ItemIO calls the function tag `#itemio:event/network_update` as the servo, each time it is connected to a network or disconnected
from it. The score `itemio.math` of the servo is 1 when it is connected, else 0.

### Example

<div class="grid" markdown>

![All the states of a servo](servos.gif)

The servos of [TransportDuct](https://github.com/edayot/TransportDuct/): insert or extract, connected or not.

</div>

This function uses four models: 0 and 1 for an insert servo, 2 and 3 for an extract servo. The odd ones are connected.

```mcfunction
# example:update_servo, in the tag #itemio:event/network_update
execute
    if entity @s[tag=example.servo]
    run function example:servo/update_model:
        scoreboard players operation #model example.math = @s itemio.math
        execute
            if entity @s[tag=itemio.servo.extract]
            run scoreboard players add #model example.math 2

        data modify entity @s Item.components."minecraft:custom_model_data".floats set value [0f]
        execute
            store result entity @s Item.components."minecraft:custom_model_data".floats[0] float 1
            run scoreboard players get #model example.math
```

??? example "The models of TransportDuct, for Minecraft 1.21.3 and older"
    TransportDuct starts at `1430117` instead of 0. Its models are in
    [its repository](https://github.com/edayot/TransportDuct/tree/master/assets/transportduct/models/block/servo).
    Since Minecraft 1.21.4, `overrides` is replaced by the
    [item model definitions](https://minecraft.wiki/w/Items_model_definition).

    ```json title="assets/minecraft/models/item/furnace.json"
    {% include "./servos.json" %}
    ```
