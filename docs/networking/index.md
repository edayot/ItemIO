# Networking

A network moves items between containers through cables.

```mermaid
flowchart LR
  A[Chest] -->|extract servo| B[Cable]
  B --- C[Cable]
  C -->|insert servo| D[Furnace]
```

- A [cable](cables.md) is an entity at the center of a block. It connects to the cables of the six blocks around it.
- A [servo](servos.md) is an item frame in the block of a cable, attached to a container.
  It takes items from this container (*extract*) or puts items in it (*insert*).
- A [network](network.md) is a group of connected cables, with their servos. ItemIO creates, merges and splits the networks
  when cables are placed and destroyed.

ItemIO only moves the items. Your datapack handles the rest: the models, the recipes, how players place and break the blocks.

New to networks? Start with [Your first network](../getting_started/first_network.md).
