# Servos

A servo links a network to a container. It is an item frame **in the block of a cable** and **attached to a container**.

## Place a servo

1. Summon an `item_frame` or a `glow_item_frame` in the block of the cable, with the container behind it.
   The container can be vanilla or [custom](../containers/index.md).
2. Add the tag `itemio.servo`, and the tag of its role:
    - `itemio.servo.extract`: takes items from the container
    - `itemio.servo.insert`: puts items in the container
3. Set its two [scores](#scores).
4. Call `#!mcfunction function #itemio:calls/servos/init` as the item frame.

[Your first network](../getting_started/first_network.md) is a complete example.

The side used by the servo is the face of the container it is attached to. It must be allowed by the
[IOConfig](../containers/index.md#ioconfig-data-structure) of a custom container.

## Destroy a servo

Call `#!mcfunction function #itemio:calls/servos/destroy` as the item frame, then kill it.

## Scores

| Score | Description |
| --- | --- |
| `itemio.servo.stack_limit` | The maximum number of items per transfer, from 1 to 64. |
| `itemio.servo.retry_limit` | The maximum number of transfers each time the network is processed. The servo stops at the first transfer that fails. Only used by extract servos. |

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

The servo of [TechnicalUtils](https://github.com/edayot/technicalutils) has four models. The connected ones are open, to let the cable through.

| 0: insert | 1: insert, connected | 2: extract | 3: extract, connected |
| --- | --- | --- | --- |
| ![Insert servo on a barrel](../assets/renders/servo_insert.png){ width="130" } | ![Insert servo on a barrel, with a cable](../assets/renders/servo_insert_connected.png){ width="130" } | ![Extract servo on a barrel](../assets/renders/servo_extract.png){ width="130" } | ![Extract servo on a barrel, with a cable](../assets/renders/servo_extract_connected.png){ width="130" } |

This function chooses between them:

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

The servo needs an item that uses the item model below. Give it this item **before** calling `#itemio:calls/servos/init`, because this
call already updates the model:

```mcfunction
item replace entity @s contents with minecraft:stone[minecraft:item_model="example:servo"]
```

Summon the item frame with `Invisible:1b` to only show the model.

??? example "The item model, with the models of TechnicalUtils"
    The four models are in
    [its repository](https://github.com/edayot/technicalutils/tree/master/src/assets/technicalutils/models/item/servo).
    Their `display` lays them flat on the container.

    ```json title="assets/example/items/servo.json"
    {% include "./servos.json" %}
    ```
