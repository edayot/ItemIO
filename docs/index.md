# ItemIO

![ItemIO](assets/banner.png){ .itemio-banner }

**ItemIO** is a Minecraft datapack library that moves items between containers, vanilla or custom.

- **Containers**: turn any custom block into a container that hoppers and other datapacks can use.
- **Networks**: connect containers with cables and move items through them.
- **Filters**: choose which items a slot, a cable or a transfer accepts.
- **Functions**: insert, extract and transfer items with a single function call.

ItemIO is an embedded library: you ship it inside your datapack, players have nothing else to download.
It supports Minecraft 26.3, 26.4 and 26.4.1.

## Where to start

<div class="grid cards" markdown>

- **[Getting started](getting_started/index.md)** - learn the vocabulary, install ItemIO and place a first container.
- **[Containers](containers/index.md)** - make a custom block compatible with hoppers and cables.
- **[Networking](networking/index.md)** - build cables and servos.
- **[Function reference](function_calls/index.md)** - every function tag you can call or listen to.
- **[Troubleshooting](troubleshooting.md)** - find out why items don't move.
- **[Migrating to 2.0.0](migration/v2.md)** - update a datapack made for ItemIO 1.x.

</div>

## In action

<div class="grid" markdown>

<video controls preload="metadata" width="100%" src="assets/full_input_compress.mp4" title="Items inserted in containers"></video>

<video controls preload="metadata" width="100%" src="assets/reverse_compress.mp4" title="Items moved through a network"></video>

<video controls preload="metadata" width="100%" src="assets/filter_compress.mp4" title="Items sorted by filters"></video>

</div>

These videos use [TransportDuct](https://github.com/edayot/TransportDuct), a datapack that adds cables and servos with ItemIO.
