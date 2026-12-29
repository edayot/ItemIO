# Containers

## Vanilla containers

Vanilla containers work without any setup: [input](../function_calls/input.md), [output](../function_calls/output.md),
[transfer](../function_calls/transfer.md) and [networks](../networking/index.md) can use them directly.

<figure markdown="span">
  ![A furnace and three drawers linked by hoppers: raw iron above, coal on the side, iron ingots below](../assets/renders/furnace_sides.png){ width="300" }
  <figcaption markdown="span">A furnace: the item to smelt enters from the top, the fuel from the sides, and the result leaves from the bottom. The drawers are custom containers.</figcaption>
</figure>

Each side gives access to the same slots as in the game. ItemIO doesn't check that the item makes sense in the slot: see
[Known limitations](../known_limitations.md#furnaces-accept-any-item-as-fuel).

Supported blocks: chests (double and copper chests included), barrels, shulker boxes, hoppers, droppers, dispensers, crafters,
shelves, furnaces, smokers, blast furnaces, brewing stands, chiseled bookshelves, decorated pots and jukeboxes.

## Custom containers

A custom container is an **entity at the center of a block**. The entity holds the configuration, the block holds the items.

1. Summon the entity at the center of the block. It can be a marker, an item display, an item frame or an armor stand.
2. Add the tag `itemio.container`, and the [other tags](#tags) you need.
3. Write the [IOConfig](#ioconfig-data-structure) in `data.itemio.ioconfig`.
4. Call `#!mcfunction function #itemio:calls/container/init` as the entity. This step is always last.

When the block is destroyed, call `#!mcfunction function #itemio:calls/container/destroy` as the entity, then kill it.

[Your first container](../getting_started/basic_usage.md) is a complete example.

!!! note
    ItemIO doesn't protect the GUI of the block: players can still put any item in any slot by hand.
    Your datapack has to handle this.

## Tags

| Tag | Effect |
| --- | --- |
| `itemio.container` | Required. Declares the entity as a container. |
| `itemio.container.hopper` | Hoppers can insert and extract items, following the IOConfig. |
| `itemio.container.nope` | Nothing can be inserted or extracted, even if the block is a vanilla container. For custom blocks that only use a container for their look. |
| `itemio.container.not_vanilla_container` | [Leaves the hoppers around alone](#hopper-protection). Use it when the block can't exchange items with hoppers anyway. |
| `itemio.container.hopper_protection_{offset}` | [Protects from hoppers further away](#hopper-protection). For blocks larger than one block. |
| `itemio.container.nbt_items` | The items [are not in the block](#items-outside-of-the-block), but in an entity for example. |
| `itemio.container.auto_handled_io` | The container [handles its items itself](#auto-handled-io). |

ItemIO reads these tags during `#itemio:calls/container/init`, so add them before.

## IOConfig Data Structure

The IOConfig is the list of the slots that can be used, stored in `data.itemio.ioconfig`. A slot that is not in the list
can't be reached. You can change the IOConfig at any time, without calling a function.

```ts
[
    {
        Slot: int,
        mode: "input" | "output",
        allowed_side: {
            north: 1b, south: 1b, east: 1b,
            west: 1b, top: 1b, bottom: 1b
        },
        filters: Filters,
        max_stack_size: int
    },
    // one entry per slot
]
```

| Field | Required | Description |
| --- | --- | --- |
| `Slot` | yes | The slot of the block, starting at 0. |
| `mode` | no | `"input"`: items can only enter. `"output"`: items can only leave. Anything else: both. |
| `allowed_side` | yes | The faces that give access to the slot, set to `1b`. The others can be left out. |
| `filters` | no | The [filters](../filters/index.md) of the slot. By default, every item is accepted. |
| `max_stack_size` | no | The largest stack that can be inserted. It can lower the limit of an item, not raise it. |

The slots are tried in the order of the list.

!!! note "Ignored items"
    ItemIO ignores the items with the custom data `{itemio:{gui:1b}}`. Use it for the items that decorate a GUI.

## Hopper protection

Vanilla hoppers know nothing about the IOConfig. ItemIO therefore blocks the hoppers around a custom container (and
[hopper minecarts and activator rails](../known_limitations.md)). With the tag `itemio.container.hopper`,
ItemIO then moves the items itself, following the IOConfig.

- `itemio.container.not_vanilla_container` turns this protection off. Use it when the block is not a vanilla container:
  hoppers have nothing to take from it.
- `itemio.container.hopper_protection_{offset}` also protects the blocks at `offset` tenths of a block around the
  container, on the X and Z axes. `offset` goes from 1 to 19: `itemio.container.hopper_protection_10` is for a distance of
  1 block, `itemio.container.hopper_protection_5` for half a block.

## Items outside of the block

By default, ItemIO uses the items of the **block** where the container entity is. Some containers have no such block. For example,
the items of a chest minecart are in the NBT of the minecart. To use a container like this:

1. Add the tag `itemio.container.nbt_items` to the container entity. ItemIO then ignores the block.
2. Write where the items are in `data.itemio.nbt_items_path`. It is the path of a list of items, in the same format as the items of
   a chest:

    | Path | |
    | --- | --- |
    | `entity @s data.Inventory` | Valid |
    | `block ~ ~ ~ Items` | Valid |
    | `entity @s data.complex_list[0]` | Not valid: it must not end with an index |

3. If the items belong to another entity, add one of these tags. They change who `@s` is in the path:

    | Tag | `@s` is |
    | --- | --- |
    | None of them | The container entity |
    | `itemio.container.nbt_items.on_vehicle` | The entity that the container entity is riding |
    | `itemio.container.nbt_items.on_passengers` | The passenger of the container entity. There must be exactly one. |

[The custom chest minecart](../getting_started/advanced_usage.md) is a complete example.

## Auto handled IO

With the tag `itemio.container.auto_handled_io`, ItemIO doesn't store the items at all: it asks your datapack to add or remove
them. Use it when the items are not a list of stacks, like a drawer that only stores a count.

See [Auto handled IO](auto_handled_io.md).

## Config location

ItemIO reads the configuration of a container in the `data` field of its entity:

| Path | Content |
| --- | --- |
| `data.itemio.ioconfig` | The [IOConfig](#ioconfig-data-structure) |
| `data.itemio.nbt_items_path` | Where the items are, when they [are not in the block](#items-outside-of-the-block) |

??? note "Locations used before 2.0.0"
    When `data.itemio.ioconfig` doesn't exist, the configuration is read from the item of the entity:

    - item frames: `Item.components."minecraft:custom_data".itemio`
    - armor stands: `equipment.head.components."minecraft:custom_data".itemio`
    - item displays: `item.components."minecraft:custom_data".itemio`

    This is slower, because the entity is read twice. Prefer `data.itemio`.
