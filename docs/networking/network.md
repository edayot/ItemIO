# How networks work

You don't need this page to build cables and servos. It explains when items move, and in which order.

## When

Each network is processed once per second. The networks are spread over the 20 ticks of the second, and at most 2 networks are
processed in the same tick. When there are more, they take turns in a random order.

[Configuration](../configuration.md) explains how to change these limits.

## In which order

When a network is processed, each extract servo does the following:

1. It lists the insert servos of the network, the nearest to its container first.
   It skips the ones attached to its own container.
2. It takes the first item of its container that its filters accept, up to its `stack_limit`.
3. It offers the item to the insert servos, in the order of the list. The item goes to the first container that accepts it.
   If nobody wants it, the servo tries the next item of its container.
4. It starts again until its `retry_limit` is reached, or until a transfer fails.

Items therefore fill the nearest container first. To send an item to another container, use [filters](../filters/index.md).

## Cooldown

When an item finds no destination, the servos around its container wait 75 to 200 ticks before they work again. This keeps
full networks cheap. After you make room in a full container, items can therefore take up to 10 seconds to move again.

## Network id

The cables and the servos of the same network share the same scores `itemio.network_id.low` and `itemio.network_id.high`.
ItemIO updates them when a cable or a servo is placed or destroyed. Read them to know if two cables are connected.
