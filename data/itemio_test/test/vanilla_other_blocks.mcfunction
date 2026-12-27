# @template itemio_test:empty_5x3x5
# @timeout 200
# Vanilla containers that are not a plain list of slots, or that only accept some items

from itemio_test:test_utils import call_input, call_output


def emit(commands):
    for command in commands:
        raw command

await delay 2s
await score #loaded itemio.math matches 1
await entity a97c9c67-fde0-4b89-926d-54fa4a866004


# Jukeboxes: one music disc, nothing else
setblock ~ ~ ~ jukebox
emit(call_input('{id:"minecraft:stone",count:1}'))
assert score #success_input itemio.io matches 0
assert not data block ~ ~ ~ RecordItem
emit(call_input('{id:"minecraft:music_disc_13",count:1}'))
assert score #success_input itemio.io matches 1
assert score #count_to_remove itemio.io matches 1
assert data block ~ ~ ~ RecordItem{id:"minecraft:music_disc_13"}
emit(call_input('{id:"minecraft:music_disc_cat",count:1}'))
assert score #success_input itemio.io matches 0
emit(call_output())
assert score #success_output itemio.io matches 1
assert data storage itemio:io output{id:"minecraft:music_disc_13",count:1}
assert not data block ~ ~ ~ RecordItem

# The components of the disc are kept
emit(call_input('{id:"minecraft:music_disc_13",count:1,components:{"minecraft:custom_name":"a"}}'))
assert data block ~ ~ ~ RecordItem.components{"minecraft:custom_name":"a"}


# Decorated pots
setblock ~2 ~ ~ decorated_pot
emit(call_input('{id:"minecraft:stone",count:10}', pos="~2 ~ ~"))
assert score #success_input itemio.io matches 1
assert data block ~2 ~ ~ item{id:"minecraft:stone",count:10}
emit(call_input('{id:"minecraft:stone",count:60}', pos="~2 ~ ~"))
assert score #count_to_remove itemio.io matches 54
assert data block ~2 ~ ~ item{count:64}
emit(call_output(max_count=4, pos="~2 ~ ~"))
assert data storage itemio:io output{id:"minecraft:stone",count:4}
assert data block ~2 ~ ~ item{count:60}


# Chiseled bookshelves: only books
setblock ~4 ~ ~ chiseled_bookshelf
emit(call_input('{id:"minecraft:stone",count:1}', pos="~4 ~ ~"))
assert not data block ~4 ~ ~ Items[0]
emit(call_input('{id:"minecraft:book",count:1}', pos="~4 ~ ~"))
assert score #success_input itemio.io matches 1
assert data block ~4 ~ ~ Items[{id:"minecraft:book"}]
emit(call_output(pos="~4 ~ ~"))
assert data storage itemio:io output{id:"minecraft:book",count:1}
assert not data block ~4 ~ ~ Items[0]


# Crafters
setblock ~ ~ ~2 crafter
emit(call_input('{id:"minecraft:stone",count:1}', pos="~ ~ ~2"))
assert score #success_input itemio.io matches 1
assert data block ~ ~ ~2 Items[{id:"minecraft:stone"}]
emit(call_output(pos="~ ~ ~2"))
assert data storage itemio:io output{id:"minecraft:stone",count:1}


# Shelves
setblock ~2 ~ ~2 oak_shelf
emit(call_input('{id:"minecraft:stone",count:3}', pos="~2 ~ ~2"))
assert score #success_input itemio.io matches 1
assert data block ~2 ~ ~2 Items[{id:"minecraft:stone",count:3}]
emit(call_output(pos="~2 ~ ~2"))
assert data storage itemio:io output{id:"minecraft:stone",count:3}


# Copper chests
setblock ~4 ~ ~2 copper_chest
emit(call_input('{id:"minecraft:stone",count:3}', pos="~4 ~ ~2"))
assert data block ~4 ~ ~2 Items[{Slot:0b,id:"minecraft:stone",count:3}]
