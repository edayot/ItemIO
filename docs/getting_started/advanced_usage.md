# Example: a custom chest minecart

!!! warning
    This is a proof of concept, not something to use in a real datapack.

A container doesn't have to be a block. This example makes a chest minecart whose first three slots only accept dirt.

A chest minecart is not one of the entities ItemIO accepts as a container, so the container is a **marker riding the
minecart**. [The end of this page](#how-itemio-finds-the-items) explains how ItemIO goes from the marker to the items of the minecart.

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

## How ItemIO finds the items

ItemIO normally uses the items of the **block** where the container entity is. A minecart is not a block: its items are in
its own NBT, in the list `Items`. Three settings of the marker tell ItemIO to look there:

| Setting | What it tells ItemIO |
| --- | --- |
| The tag `itemio.container.nbt_items` | "My items are not in a block. Look at the path written in `nbt_items_path`." |
| `nbt_items_path` set to `entity @s Items` | "They are in the list `Items` of the entity `@s`." |
| The tag `itemio.container.nbt_items.on_vehicle` | "`@s` is the entity I'm riding: the minecart." Without this tag, `@s` is the marker, which has no items. |

You can do the same for any container whose items are not in a block: see
[Items outside of the block](../containers/index.md#items-outside-of-the-block).
