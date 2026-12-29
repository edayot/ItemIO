# Input

`#itemio:calls/input` inserts an item in the container at the current position.

## Inputs

| Name | Type | Description |
| --- | --- | --- |
| `itemio:io input` | storage | The item to insert: `{id, count, components}`. The count must be between 1 and 99. |
| `itemio:io input_side` | storage | The [side](index.md#sides) the item enters from. |

## Outputs

| Name | Type | Description |
| --- | --- | --- |
| `#success_input itemio.io` | score | 1 if at least one item was inserted, else 0. |
| `#count_to_remove itemio.io` | score | The number of items inserted. |
| `itemio:io output` | storage | What is left of the item. |

ItemIO only fills the container. Removing the items from where they come from is up to you.

## Example

This function inserts the item held by a player in the container below them, then removes what was inserted from their hand:

```mcfunction
# example:insert_hand, executed as and at the player
execute
    if items entity @s weapon.mainhand *
    run function example:insert_hand/run:
        data modify storage itemio:io input set from entity @s SelectedItem
        data modify storage itemio:io input_side set value "top"
        execute positioned ~ ~-1 ~ run function #itemio:calls/input

        execute
            if score #success_input itemio.io matches 1
            run item modify entity @s weapon.mainhand example:remove_inserted
```

The item modifier removes `#count_to_remove` items from the stack:

```json title="data/example/item_modifier/remove_inserted.json"
{
  "type": "minecraft:set_count",
  "count": {
    "type": "minecraft:mul",
    "inputs": [
      -1,
      {
        "type": "minecraft:score",
        "target": {
          "type": "minecraft:fixed",
          "name": "#count_to_remove"
        },
        "score": "itemio.io",
        "fallback": 0
      }
    ]
  },
  "add": true
}
```
