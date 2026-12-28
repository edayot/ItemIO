# Filters

A filter decides which items are accepted. You can use filters:

- on the slots of a container, in its [IOConfig](../containers/index.md#ioconfig-data-structure)
- on [servos](../networking/servos.md#configuration)
- on [output](../function_calls/output.md) and [transfer](../function_calls/transfer.md) calls
- in your own functions, with [`#itemio:calls/filters_v2`](function_calls.md#itemiocallsfilters_v2)

<figure markdown="span">
  ![A barrel linked by cables to three drawers: diamonds, gold ingots and iron ingots](../assets/renders/sorting.png){ width="560" }
  <figcaption markdown="span">Each insert servo has its own filter: the items of the barrel are sorted.</figcaption>
</figure>

## How they combine

Filters are always written as a **list**. An item is accepted when **at least one** filter of the list matches. A filter
matches when **all** its fields match.

```SNBT
[
    {
        id: ["minecraft:diamond_sword", "minecraft:diamond_axe"],
        item_predicate: "*[minecraft:enchantments~[{}]]"
    },
    {
        id: ["minecraft:emerald"]
    }
]
```

This list accepts:

- diamond swords and diamond axes, **if** they are enchanted
- **or** emeralds

An empty list, or no list at all, accepts every item.

## Pages

<div class="grid cards" markdown>

- **[Built-in filters](integrated_filters.md)** - filter by id, tag, custom data or predicate.
- **[Data types](data_types.md)** - the exact format of a filter.
- **[Custom filters](function_calls.md)** - add your own filters, or test an item yourself.

</div>
