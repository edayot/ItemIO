# Configuration

The settings of ItemIO are scores of the objective `itemio.math`. They apply to the whole world, so every datapack that uses
ItemIO shares them.

| Score | Default | Description |
| --- | --- | --- |
| `#max_network_per_tick` | 2 | The maximum number of networks processed in the same tick. 0 means no limit. |
| `#max_servos_per_tick` | 128 | The maximum number of extract servos processed in the same tick. 0 means no limit. |
| `#process_queue` | 20 | The number of ticks between two processings of the same network. |
| `#hopper_speed` | 8 | The number of ticks between two transfers of the hoppers around a [custom container](containers/index.md#hopper-protection). 8 is the speed of vanilla hoppers. |

## Change a setting

`#max_network_per_tick` and `#max_servos_per_tick` keep their value. Set them once, from the chat or from a function:

```mcfunction
scoreboard players set #max_network_per_tick itemio.math 5
```

`#process_queue` and `#hopper_speed` go back to their default each time the datapacks are loaded. To change them, set them after
ItemIO is loaded, in a function of the tag `#load:post_load`:

```json title="data/load/tags/function/post_load.json"
{
  "values": [
    "example:configure_itemio"
  ]
}
```

```mcfunction title="data/example/function/configure_itemio.mcfunction"
scoreboard players set #hopper_speed itemio.math 4
```

!!! warning "Lowering these two in an existing world"
    Containers and networks get their turn when they are placed, between 0 and the setting. If you lower the setting afterwards, the ones
    with a turn above the new value are never processed again. Call their `init` function again to fix them. Raising the
    setting is always safe.

## Which limit to change

With the default settings, 40 networks can be processed per second. Beyond that, networks take turns in a random order, and each
one is processed less often.

If a world has many networks and the server keeps up, raise `#max_network_per_tick`. If ItemIO uses too much of the tick, lower it, or
raise `#process_queue`.
