# Output

`#itemio:calls/output` extracts an item from the container at the current position. Only one stack is extracted per call.

## Inputs

| Name | Type | Description |
| --- | --- | --- |
| `#max_output_count itemio.io` | score | The maximum number of items to extract, at least 1. |
| `itemio:io output_side` | storage | The [side](index.md#sides) the item leaves from. |
| `itemio:io filters` | storage | Optional. The [filters](../filters/index.md) of the item to extract. |
| `itemio:io input` | storage | Optional. The exact item to extract, ignoring the count. Not used when `filters` is set. |

!!! warning "Remove the inputs you don't use"
    ItemIO keeps the values of the previous call. If you don't use `filters` or `input`, remove them before the call, like in the
    example below.

## Outputs

| Name | Type | Description |
| --- | --- | --- |
| `#success_output itemio.io` | score | 1 if an item was extracted, else 0. |
| `itemio:io output` | storage | The item extracted. Only valid when the call succeeds. |

## Example

This function takes up to 16 diamonds from the container below, and drops them:

```mcfunction
# example:take_diamonds
scoreboard players set #max_output_count itemio.io 16
data modify storage itemio:io output_side set value "wireless"
data modify storage itemio:io filters set value [{id:["minecraft:diamond"]}]
data remove storage itemio:io input
execute positioned ~ ~-1 ~ run function #itemio:calls/output

execute
    if score #success_output itemio.io matches 1
    run function example:take_diamonds/drop:
        # An item entity can't be empty: summon it with any item, then replace it
        summon item ~ ~ ~ {Tags:["example.drop"],Item:{id:"minecraft:stone",count:1}}
        data modify entity @n[type=item,tag=example.drop] Item set from storage itemio:io output
        tag @n[type=item,tag=example.drop] remove example.drop
```
