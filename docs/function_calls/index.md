# Function reference

ItemIO is used through function tags. Tags in `itemio:calls` are functions that **you call**. Tags in `itemio:event` are
functions that **ItemIO calls**: add your own functions to them.

The tags, scores and storages described in this documentation are stable. Anything else is internal, and can change in any version.

## Functions you call

### Move items

Run them **at the block** of the container. The executing entity doesn't matter.

| Function | What it does |
| --- | --- |
| [`#itemio:calls/input`](input.md) | Inserts an item in a container |
| [`#itemio:calls/output`](output.md) | Extracts an item from a container |
| [`#itemio:calls/transfer`](transfer.md) | Moves an item from a container to another one |

### Declare blocks

Run them **as the entity** of the block, after setting its tags and its data.

| Function | When | Details |
| --- | --- | --- |
| [`#itemio:calls/container/init`](../containers/index.md#custom-containers) | A container is placed | |
| [`#itemio:calls/container/destroy`](../containers/index.md#custom-containers) | A container is destroyed | Before killing the entity |
| [`#itemio:calls/cables/init`](../networking/cables.md#place-a-cable) | A cable is placed | |
| [`#itemio:calls/cables/destroy`](../networking/cables.md#destroy-a-cable) | A cable is destroyed | Also **at** the entity |
| [`#itemio:calls/servos/init`](../networking/servos.md#place-a-servo) | A servo is placed | |
| [`#itemio:calls/servos/destroy`](../networking/servos.md#destroy-a-servo) | A servo is destroyed | Before killing the entity |

### Others

| Function | What it does |
| --- | --- |
| [`#itemio:calls/filters_v2`](../filters/function_calls.md#itemiocallsfilters_v2) | Tests an item with a list of filters |
| [`#itemio:calls/offer`](../containers/auto_handled_io.md#give-items) | Offers an item, only during `#itemio:event/auto_handled_output` |

## Functions ItemIO calls

| Function tag | Called | As |
| --- | --- | --- |
| [`#itemio:event/cable_update`](../networking/cables.md#change-the-model) | The connections of a cable change | The cable |
| [`#itemio:event/network_update`](../networking/servos.md#change-the-model) | A servo is connected or disconnected | The servo |
| [`#itemio:event/filter_v2`](../filters/function_calls.md#itemioeventfilter_v2) | A filter is tested | Any entity |
| [`#itemio:event/auto_handled_input`](../containers/auto_handled_io.md#accept-items) | An item enters an auto handled container | The container |
| [`#itemio:event/auto_handled_output`](../containers/auto_handled_io.md#give-items) | An item leaves an auto handled container | The container |

These tags are called for the blocks of every datapack. Always check that the entity is yours first.

## Sides

The functions that move items need a side: `"north"`, `"south"`, `"east"`, `"west"`, `"top"`, `"bottom"` or `"wireless"`.

It is the face of the container the item goes through. `"wireless"` ignores the sides: all the slots of the container can be used.

## Ignored items

ItemIO ignores the items with the custom data `{itemio:{gui:1b}}`, in every container.
