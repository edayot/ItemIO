from beet import Context, Predicate
import json
import semver


def load_tags(ctx: Context, mc_version: str) -> set[str]:
    """
    The item tags of a version of Minecraft (cached).

    A function using an unknown tag doesn't load : the tags missing from a supported version
    are tested by a macro, only parsed when it is called.
    """
    URL = f"https://raw.githubusercontent.com/misode/mcmeta/{mc_version}-registries/tag/item/data.json"
    with open(ctx.cache["itemio"].download(URL)) as f:
        return set(json.load(f))

tags_by_version = []
for mc_version in ctx.meta["mc_supports"]:
    tags_by_version.append(load_tags(ctx, mc_version))
all_tags = sorted(set.union(*tags_by_version))
common_tags = set.intersection(*tags_by_version)


execute 
    if score #filter.valid_item itemio.io matches 1 
    if data storage itemio:io filter.minecraft 
    as a97c9c67-fde0-4b89-926d-54fa4a866004 
    run function ~/_check_all:
        for tag in all_tags:
            function_name = "itemio:impl/filters/minecraft_tags/" + tag
            arguments = ""
            if tag not in common_tags:
                arguments = f' {{tag:"{tag}"}}'
            raw f"execute if score #filter.valid_item itemio.io matches 1 if data storage itemio:io filter.minecraft.\"{tag}\" run function {function_name}{arguments}"
            function function_name:
                scoreboard players set #filter.valid_item itemio.io 0
                data remove entity @s item
                data modify entity @s item set from storage itemio:io item
                if tag in common_tags:
                    execute if items entity @s container.0 f"#{tag}" run scoreboard players set #filter.valid_item itemio.io 1
                else:
                    $execute if items entity @s container.0 #$(tag) run scoreboard players set #filter.valid_item itemio.io 1
