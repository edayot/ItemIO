# Auto handled IO

With the tag `itemio.container.auto_handled_io`, a container stores its items in its own way: a score, a storage, the data of
an entity... ItemIO asks it to accept or give items through two function tags. Add your functions to these tags.

Both are called **as the container entity, at the center of the block**. They are called for every auto handled container, so
start by checking that the container is yours.

## Accept items

ItemIO calls `#itemio:event/auto_handled_input` when an item is about to be inserted.

| | Name | Type | Description |
| --- | --- | --- | --- |
| Input | `itemio:io input` | storage | The item to insert |
| Input | `itemio:io input_side` | storage | The side it comes from |
| Output | `#count_to_remove itemio.io` | score | The count you accept, 0 if you don't set it |

Store the item, then set the count you accepted. ItemIO does the rest.

```mcfunction
# example:auto_handled_input, in the tag #itemio:event/auto_handled_input
execute
    if entity @s[tag=example.my_block]
    if data storage itemio:io input{id:"minecraft:stone"}
    run function example:my_block/input:
        # This container only stores stone, without any limit
        execute store result score #count example.math run data get storage itemio:io input.count
        scoreboard players operation @s example.stone_count += #count example.math
        scoreboard players operation #count_to_remove itemio.io = #count example.math
```

## Give items

ItemIO calls `#itemio:event/auto_handled_output` when an item is about to be extracted. Offer your stacks one by one with
`#!mcfunction function #itemio:calls/offer`, until one is taken.

```mermaid
sequenceDiagram
  participant I as ItemIO
  participant C as Your container
  I->>C: event/auto_handled_output
  C->>I: calls/offer (first stack)
  I-->>C: success_output = 0 (refused)
  C->>I: calls/offer (second stack)
  I-->>C: success_output = 1 (taken)
  Note over C: Remove the count
```

ItemIO checks the filters, the exact item and the maximum count asked by the call. During a transfer, it also moves the item
to its destination.

`#itemio:calls/offer`:

| | Name | Type | Description |
| --- | --- | --- | --- |
| Input | `itemio:io offer` | storage | The item you offer, with the count you have |
| Output | `#success_output itemio.io` | score | 1 if the item is taken: stop offering |
| Output | `#count_to_remove itemio.io` | score | The count to remove from your container |
| Output | `itemio:io output` | storage | The item taken |

```mcfunction
# example:auto_handled_output, in the tag #itemio:event/auto_handled_output
execute
    if entity @s[tag=example.my_block]
    if score @s example.stone_count matches 1..
    run function example:my_block/output:
        data modify storage itemio:io offer set value {id:"minecraft:stone",count:1}
        execute store result storage itemio:io offer.count int 1 run scoreboard players get @s example.stone_count
        function #itemio:calls/offer
        execute
            if score #success_output itemio.io matches 1
            run scoreboard players operation @s example.stone_count -= #count_to_remove itemio.io
        # With several kinds of items, offer the next one if this one is refused
```

??? note "What the call is asking for"
    You don't need these values, `#itemio:calls/offer` checks them. They can help you to skip stacks early.
    Don't modify them.

    | Name | Type | Description |
    | --- | --- | --- |
    | `itemio:io filters` | storage | The filters of the call |
    | `itemio:io input` | storage | The exact item asked by the call |
    | `itemio:io output_side` | storage | The side the item leaves from |
    | `#max_output_count itemio.io` | score | The maximum count |
