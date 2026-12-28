# 🚧 Known limitations

This section lists the known limitations of ItemIO, and what differs from the vanilla game.


## Hoppers don't pick up items on top of them

The vanilla behavior of the hoppers around a custom container (the hopper below it, and the hoppers facing it) is disabled.
With the [``itemio.container.hopper``](containers/index.md#itemiocontainerhopper) tag, ItemIO emulates their transfers between containers, but not the pickup of dropped items :
these hoppers can't pick up the items on top of them.

Implementing this behavior would greatly reduce the performance of the datapack.

The other hoppers are not affected, nor are the hoppers around a container with the
[``itemio.container.not_vanilla_container``](containers/index.md#itemiocontainernot_vanilla_container) tag, which are not disabled.
