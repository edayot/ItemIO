# Installation

## What you need to know first

- How a [datapack](https://minecraft.wiki/w/Data_pack) works, and what a
  [function tag](https://minecraft.wiki/w/Function_(Java_Edition)#Invocation_from_function_tags) is.
- How to place a custom block. [Smithed Custom Block](https://wiki.smithed.dev/libraries/custom-block/) can do it for you.

## Add ItemIO to your datapack

1. Download `itemio_<version>_dp.zip` from the [latest release](https://github.com/edayot/ItemIO/releases/latest).
2. Copy the content of its `data` folder into the `data` folder of your datapack.
   The zip already contains [LanternLoad](https://github.com/LanternMC/load), which ItemIO uses to start.
3. If a file already exists in your datapack, merge the two instead of replacing yours. This concerns:
    - `data/load/tags/function/load.json`: add `#itemio:load` to your `values`
    - `data/minecraft/tags/function/load.json`: keep the entries of both files

ItemIO must be loaded before your own functions, so put it first:

```json title="data/load/tags/function/load.json"
{
  "values": [
    "#itemio:load",
    "example:load"
  ]
}
```

!!! note "Several datapacks with ItemIO"
    Each datapack can ship its own copy. When a world has several versions, only the most recent one runs.

## Check that it works

Give yourself the tag `convention.debug`, then reload:

```mcfunction
tag @s add convention.debug
reload
```

After about a second, the chat shows `[Loaded ItemIO <version>]` with your version. Before this message, the functions of
ItemIO do nothing.

## Next step

Place [your first container](basic_usage.md).
