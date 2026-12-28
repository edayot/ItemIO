# Custom filters

## `#itemio:event/filter_v2`

Add a function to this tag to create your own filter. ItemIO calls the tag for each filter it tests.

| | Name | Type | Description |
| --- | --- | --- | --- |
| Input | `itemio:io filter` | storage | The filter to test |
| Input | `itemio:io item` | storage | The item to test |
| Input and output | `#filter.valid_item itemio.io` | score | 1 while the item is accepted, 0 when a filter refused it |

!!! warning
    Don't modify the two storages: the other filters read them after yours.

A custom filter follows three steps:

1. Do nothing if the item is already refused, or if the filter doesn't have your field.
2. Refuse the item.
3. Accept it again if it matches.

Put your field in your own namespace, so it doesn't conflict with other datapacks. This example accepts the items with at least
the tier asked by the filter:

```mcfunction
# example:filters, in the tag #itemio:event/filter_v2
execute
    if score #filter.valid_item itemio.io matches 1
    if data storage itemio:io filter.example.min_tier
    run function example:filters/min_tier:
        scoreboard players set #filter.valid_item itemio.io 0

        execute store result score #min_tier example.math run data get storage itemio:io filter.example.min_tier
        execute store result score #tier example.math run data get storage itemio:io item.components."minecraft:custom_data".example.tier

        execute
            if score #tier example.math >= #min_tier example.math
            run scoreboard players set #filter.valid_item itemio.io 1
```

It can now be used everywhere, alone or with other fields:

```SNBT
{
    example: {min_tier: 2}
}
```

The built-in filters work the same way. See
[their source](https://github.com/edayot/ItemIO/blob/master/data/itemio/functions/impl/filters/repart.mcfunction) for more examples.

## `#itemio:calls/filters_v2`

Call this function to test an item yourself.

| | Name | Type | Description |
| --- | --- | --- | --- |
| Input | `itemio:io filters` | storage | The [list of filters](data_types.md#filters) |
| Input | `itemio:io item` | storage | The item to test |
| Output | `#filters.valid_item itemio.io` | score | 1 if the item is accepted, else 0 |

```mcfunction
data modify storage itemio:io filters set value [{id:["minecraft:dirt"]}]
data modify storage itemio:io item set from entity @s SelectedItem
function #itemio:calls/filters_v2
execute if score #filters.valid_item itemio.io matches 1 run say This is dirt
```

!!! note
    The names are close: `#filter.valid_item` is the result of one filter, `#filters.valid_item` is the result of the list.
