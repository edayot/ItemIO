# Built-in filters

Each section describes one field of a filter. To combine several fields, see
[How they combine](index.md#how-they-combine).

| Field | Accepts |
| --- | --- |
| [`id`](#minecraft-id) | Items with one of these ids |
| [`item_predicate`](#items-predicate) | Items that match a predicate, or an item tag |
| [`ctc`](#ctc-common-traits-convention) | Custom items identified by the Common Traits Convention |
| [`smithed`](#smithed-id-smithed-convention) | Custom items identified by the Smithed convention |
| [`energy`](#energy) | Items that store energy |
| [`merge`](#merge-filter) | Items that contain some data |
| [`minecraft`](#minecraft-tags) | Items of a tag (deprecated) |

## Minecraft ID

Accepts the items with one of the ids of the list.

```SNBT
{
    id: ["minecraft:crafting_table", "minecraft:barrel", "minecraft:iron_nugget"]
}
```

Custom items share the id of the vanilla item they are based on. Use another filter to recognise them.

## Items predicate

Accepts the items that match a predicate, written like in the command `execute if items`.
This is the most flexible filter.

```SNBT
{
    item_predicate: "#minecraft:bookshelf_books"
}
```

Some useful predicates:

| Predicate | Accepts |
| --- | --- |
| `#minecraft:bookshelf_books` | Every item of a tag |
| `*[minecraft:enchantments~[{}]]` | Any enchanted item |
| `minecraft:potion[minecraft:potion_contents={potion:"minecraft:water"}]` | Water bottles |
| `*[minecraft:custom_data~{example:{my_item:1b}}]` | Items with this custom data |

!!! warning "Don't write `*[minecraft:enchantments]`"
    Every item has this component, even without any enchantment, so this predicate accepts everything.

## CTC (Common Traits Convention)

Accepts the custom items with one of these `ctc` ids and sources, stored in their custom data.

```SNBT
{
    ctc: [
        {id: "drawer", from: "airdox_:simpledrawer"},
        {id: "new_drawer", from: "airdox_:simpledrawer"}
    ]
}
```

This filter accepts the two kinds of drawers of [SimpleDrawer](https://github.com/edayot/SimpleDrawer).

An entry without `id` accepts every item of the source:

```SNBT
{
    ctc: [
        {from: "airdox_:simpledrawer"}
    ]
}
```

## Smithed ID (Smithed Convention)

Accepts the custom items with one of these ids in `smithed.id`, in their custom data.

```SNBT
{
    smithed: {
        id: ["example:copper_wrench", "example:iron_wrench"]
    }
}
```

## Energy

Accepts the items that store energy, as defined by
[DatapackEnergy](https://github.com/ICY105/DatapackEnergy#nbt-format).

```SNBT
{
    energy: 1b
}
```

Only the presence of the field matters: `energy: 0b` does the same thing. Remove the field to accept other items.

## Merge Filter

Accepts the items that already contain this data. ItemIO merges the data into a copy of the item, and accepts the item if
nothing changed.

```SNBT
{
    merge: {
        components: {"minecraft:custom_data": {example: {tier: 2}}}
    }
}
```

!!! warning "Lists must be identical"
    A merge replaces lists instead of combining them. If the data contains a list, the item must have exactly the same one.

## Minecraft Tags

!!! warning "Deprecated"
    This filter is slow, because it tests every item tag of the game. Use an [item predicate](#items-predicate) instead:
    `{item_predicate: "#minecraft:bookshelf_books"}`

Accepts the items of a tag. The [list of the tags](https://github.com/misode/mcmeta/tree/registries/tag/item) is available
on GitHub.

```SNBT
{
    minecraft: {
        bookshelf_books: 1b
    }
}
```
