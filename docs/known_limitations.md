# Known limitations

What differs from the vanilla game when ItemIO is installed.

## Furnaces accept any item as fuel

When a servo or a function call inserts an item from the side of a furnace, a smoker or a blast furnace, ItemIO puts it in the fuel slot
without checking that it burns. Use a [filter](filters/index.md) on the servo or on the destination:

```SNBT
[{item_predicate: "#minecraft:coals"}]
```

## Around custom containers

The next limitations only concern the blocks around **custom containers**, except the ones with the tag
[`itemio.container.not_vanilla_container`](containers/index.md#hopper-protection).

### Hoppers don't pick up items on top of them

ItemIO disables the hopper below a custom container and the hoppers that face it. With the tag
[`itemio.container.hopper`](containers/index.md#tags), it moves the items between the containers in their place, but these hoppers
don't pick up the items dropped on top of them.

Supporting this would cost too much performance. Other hoppers are not affected.

### Hopper minecarts don't work under a container

A hopper minecart would ignore the IOConfig of the container above it. ItemIO disables it while it is there, and enables it
again when it leaves.

### Activator rails break under a container

An activator rail could enable a hopper minecart again. ItemIO breaks the activator rails placed one or two blocks below a custom
container, directly under it or next to that position.
