# Example: a custom chest minecart

!!! warning
    This is a proof of concept, not something to use in a real datapack.

A container doesn't have to be a block. This example makes a chest minecart whose first three slots only accept dirt.

A chest minecart is not one of the entities ItemIO accepts as a container. The container is a marker riding the minecart,
and two tags tell ItemIO where the items are:

- `itemio.container.nbt_items`: the items are at the NBT path `data.itemio.nbt_items_path`, not in a block
- `itemio.container.nbt_items.on_vehicle`: read this path as the vehicle of the marker

```mcfunction
summon chest_minecart ~ ~ ~ {
    Tags: ["example.chest_minecart", "example.chest_minecart.summoned"],
    Passengers: [{
        id: "minecraft:marker",
        Tags: [
            "itemio.container",
            "itemio.container.hopper",
            "itemio.container.nbt_items",
            "itemio.container.nbt_items.on_vehicle"
        ]
    }]
}

execute
    as @e[tag=example.chest_minecart.summoned]
    run function example:chest_minecart/on_summon:
        tag @s remove example.chest_minecart.summoned
        execute
            on passengers
            run function example:chest_minecart/on_summon_marker:
                data modify entity @s data.itemio.ioconfig set value []
                for slot in range(3):
                    data modify entity @s data.itemio.ioconfig append value {
                        Slot: slot,
                        mode: "input",
                        allowed_side: {north: 1b, south: 1b, east: 1b, west: 1b, top: 1b, bottom: 1b},
                        filters: [{id: ["minecraft:dirt"]}]
                    }

                # "@s" is the minecart here, because of the tag on_vehicle
                data modify entity @s data.itemio.nbt_items_path set value "entity @s Items"

                function #itemio:calls/container/init
```

The `for` loop is a feature of bolt: it writes the command once per slot.

See [Items stored somewhere else](../containers/index.md#items-stored-somewhere-else) for the details of these tags.
