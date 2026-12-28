# Transfer

`#itemio:calls/transfer` moves an item from the container at the current position to one of several destinations.
Only one stack is moved per call.

The destinations are tried in order, and the item goes to the first one that accepts it.

## Inputs

| Name | Type | Description |
| --- | --- | --- |
| `#max_output_count itemio.io` | score | The maximum number of items to move, at least 1. |
| `itemio:io output_side` | storage | The [side](index.md#sides) the item leaves from. |
| `itemio:io filters` | storage | Optional. The [filters](../filters/index.md) of the item to move. |
| `itemio:io input` | storage | Optional. The exact item to move, ignoring the count. Not used when `filters` is set. |
| `itemio:io destinations` | storage | The [list of destinations](#list-of-destinations). Without it, ItemIO uses the [markers](#destination-markers). |

!!! warning "Remove the inputs you don't use"
    ItemIO keeps `filters` and `input` from the previous call. Remove them if you don't use them, like in the example below.

## Outputs

| Name | Type | Description |
| --- | --- | --- |
| `#success_transfer itemio.io` | score | 1 if at least one item was moved, else 0. |

## Example

This function moves 4 items from the barrel above to the container just below that barrel:

```mcfunction
scoreboard players set #max_output_count itemio.io 4
data modify storage itemio:io output_side set value "bottom"
data remove storage itemio:io input
data remove storage itemio:io filters
data modify storage itemio:io destinations set value [{dx:0,dy:-1,dz:0,input_side:"top"}]
execute positioned ~ ~1 ~ run function #itemio:calls/transfer
```

## List of destinations

The recommended way to give the destinations. They are tried in the order of the list. ItemIO removes the list at the end of the
call, so set it each time.

```ts
[
    {
        x: number, y: number, z: number,
        input_side: string,
        filters: Filters,
        items: Item[],
        stack_limit: int
    }
]
```

| Field | Required | Description |
| --- | --- | --- |
| `x`, `y`, `z` | yes | The position of the destination. |
| `dx`, `dy`, `dz` | | The position relative to the origin. Replaces `x`, `y`, `z`. |
| `input_side` | yes | The [side](index.md#sides) the item enters from. |
| `filters` | no | The [filters](../filters/index.md) of the destination. |
| `items` | no | A list of exact items. The item must be one of them. Not used when `filters` is set. |
| `stack_limit` | no | The maximum number of items inserted. |

## Destination markers

Without a list, the destinations are all the loaded entities with the tag `itemio.transfer.destination`, the nearest to the origin
first. A destination in the block of the origin is ignored.

This is slower than the list, because ItemIO has to search the entities. Remember to remove them after the call.

| Path or score | Description |
| --- | --- |
| `data.itemio.input_side` | The [side](index.md#sides) the item enters from. `data.itemio.ioconfig.input_side` also works. |
| `data.itemio.ioconfig.filters` | Optional. The [filters](../filters/index.md) of the destination. |
| `data.itemio.ioconfig.items` | Optional. A list of exact items. Not used when `filters` is set. |
| `itemio.servo.stack_limit` | Optional score. The maximum number of items inserted. |
