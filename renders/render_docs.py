"""Renders the 3D images of the documentation with model_resolver.

The cables and the servos use the models of https://github.com/edayot/technicalutils,
the drawer uses the one of https://github.com/edayot/SimpleDrawer.
"""

from copy import deepcopy
from dataclasses import dataclass, field
from math import cos, radians, sin, sqrt
from pathlib import Path

from beet import Context, ItemModel, Model, Structure
from model_resolver import Render
from nbtlib import Compound, Double, Float, Int, List, String
from PIL import Image

OUTPUT = Path(__file__).parent.parent / "docs" / "assets" / "renders"
RENDER_SIZE = 2048
ZOOM = 2.5
MAX_WIDTH = 1200
MARGIN = 8

# model_resolver 2.0.0 draws the entities half a block too far on every axis, compared to the blocks
ENTITY_OFFSET = -0.5

Position = tuple[int, int, int]

SIDES: dict[str, Position] = {
    "top": (0, 1, 0),
    "bottom": (0, -1, 0),
    "north": (0, 0, -1),
    "south": (0, 0, 1),
    "west": (-1, 0, 0),
    "east": (1, 0, 0),
}

# The model of a servo lies on the floor: rotation that puts it on the face of its container,
# by side of the container
HALF = sqrt(0.5)
SERVO_ROTATIONS: dict[str, tuple[float, float, float, float]] = {
    "bottom": (0, 0, 0, 1),
    "top": (1, 0, 0, 0),
    "north": (HALF, 0, 0, HALF),
    "south": (-HALF, 0, 0, HALF),
    "west": (0, 0, -HALF, HALF),
    "east": (0, 0, HALF, HALF),
}


def neighbor(pos: Position, side: str) -> Position:
    x, y, z = (a + b for a, b in zip(pos, SIDES[side]))
    return x, y, z


@dataclass
class Scene:
    """A structure: vanilla blocks, and the entities of the cables and servos."""

    ctx: Context
    size: Position
    yaw: float = 30
    """0 looks at the south side. More than 0 also shows the west side, less than 0 the east side."""
    pitch: float = 30
    blocks: dict[Position, tuple[str, dict[str, str]]] = field(default_factory=dict)
    cables: set[Position] = field(default_factory=set)
    servos: dict[tuple[Position, str], str] = field(default_factory=dict)
    entities: list[Compound] = field(default_factory=list)

    def block(self, pos: Position, name: str, **properties: str):
        self.blocks[pos] = (name, properties)

    def cable(self, *positions: Position):
        self.cables.update(positions)

    def servo(self, cable: Position, side: str, kind: str):
        """A servo in the block of a cable, attached to the container on this side."""
        self.servos[cable, side] = kind

    def drawer(self, pos: Position, *items: str):
        """A drawer facing south, with one slot per item, from top to bottom."""
        x, y, z = pos
        slots = len(items)
        # its front is on the north side of the model
        self.display(
            (x + 0.5, y + 0.5, z + 0.5),
            self.item_model(f"simpledrawer:item/new_drawer/oak_{slots}"),
            yaw=0,
        )
        for i, item in enumerate(items):
            self.display(
                (x + 0.5, y + 1 - (i + 0.5) / slots - 0.03, z + 1.01),
                item,
                scale=(0.7 / slots, 0.7 / slots, 0.01),
                context="gui",
            )

    def nearness(self, pos: tuple[float, ...]) -> float:
        """How close to the camera a position is."""
        yaw, pitch = radians(self.yaw), radians(self.pitch)
        x, y, z = pos
        return -x * sin(yaw) * cos(pitch) + y * sin(pitch) + z * cos(yaw) * cos(pitch)

    def display(
        self,
        pos: tuple[float, float, float],
        model: str,
        rotation: tuple[float, float, float, float] = (0, 0, 0, 1),
        scale: tuple[float, float, float] = (1, 1, 1),
        yaw: float = 180,
        context: str = "none",
    ):
        # an item display turns its model by 180 degrees, a yaw of 180 cancels it
        self.entities.append(
            Compound(
                pos=List[Double](Double(x + ENTITY_OFFSET) for x in pos),
                blockPos=List[Int](Int(int(x)) for x in pos),
                nbt=Compound(
                    id=String("minecraft:item_display"),
                    item_display=String(context),
                    Rotation=List[Float]([Float(yaw), Float(0)]),
                    item=Compound(
                        id=String("minecraft:stone"),
                        count=Int(1),
                        components=Compound({"minecraft:item_model": String(model)}),
                    ),
                    transformation=Compound(
                        translation=List[Float](map(Float, (0, 0, 0))),
                        left_rotation=List[Float](map(Float, rotation)),
                        right_rotation=List[Float](map(Float, (0, 0, 0, 1))),
                        scale=List[Float](map(Float, scale)),
                    ),
                ),
            )
        )

    def cable_model(self, pos: Position) -> str:
        """The model of a cable, with only the arms of its connected sides."""
        sides = [
            side
            for side in SIDES
            if neighbor(pos, side) in self.cables or (pos, side) in self.servos
        ]
        name = f"itemio_docs:cable_{'_'.join(sides) or 'alone'}_{self.yaw}_{self.pitch}".replace("-", "m")
        data = deepcopy(self.ctx.assets.models["technicalutils:item_cable/wire_base"].data)
        data["elements"] = [
            element
            for element in data["elements"]
            if element["name"].split("_")[0] in ("center", *sides)
        ]
        # the glass is translucent: draw it last, from the farthest to the closest
        data["elements"].sort(
            key=lambda element: (
                element["name"].endswith("glass"),
                self.nearness([a + b for a, b in zip(element["from"], element["to"])]),
            )
        )
        del data["groups"]
        self.ctx.assets.models[name] = Model(data)
        return self.item_model(name)

    def item_model(self, model: str) -> str:
        self.ctx.assets.item_models[model] = ItemModel(
            {"model": {"type": "minecraft:model", "model": model}}
        )
        return model

    def structure(self) -> Structure:
        for ((x, y, z), side), kind in self.servos.items():
            self.display(
                (x + 0.5, y + 0.5, z + 0.5),
                self.item_model(f"technicalutils:item/servo/{kind}_connected"),
                rotation=SERVO_ROTATIONS[side],
                yaw=0,
            )
        for pos in sorted(self.cables, key=self.nearness):
            x, y, z = pos
            self.display((x + 0.5, y + 0.5, z + 0.5), self.cable_model(pos))
        palette: list[Compound] = []
        blocks: list[Compound] = []
        for pos, (name, properties) in self.blocks.items():
            state = Compound(
                Name=String(f"minecraft:{name}"),
                Properties=Compound({k: String(v) for k, v in properties.items()}),
            )
            if state not in palette:
                palette.append(state)
            blocks.append(
                Compound(state=Int(palette.index(state)), pos=List[Int](map(Int, pos)))
            )
        return Structure(
            Compound(
                DataVersion=Int(0),
                size=List[Int](map(Int, self.size)),
                palette=List[Compound](palette),
                blocks=List[Compound](blocks),
                entities=List[Compound](self.entities),
            )
        )


def first_network(ctx: Context) -> Scene:
    """What the function of the tutorial places, with models."""
    scene = Scene(ctx, (4, 1, 1), yaw=7)
    scene.block((0, 0, 0), "barrel", facing="north", open="false")
    scene.cable((1, 0, 0), (2, 0, 0))
    scene.block((3, 0, 0), "barrel", facing="north", open="false")
    scene.servo((1, 0, 0), "west", "extract")
    scene.servo((2, 0, 0), "east", "insert")
    return scene


def concepts(ctx: Context) -> Scene:
    """A line of cables above a barrel, a furnace and a custom container."""
    scene = Scene(ctx, (5, 2, 1))
    scene.block((0, 0, 0), "barrel", facing="up", open="false")
    scene.block((2, 0, 0), "furnace", facing="south", lit="true")
    scene.drawer((4, 0, 0), "minecraft:iron_ingot")
    scene.cable(*((x, 1, 0) for x in range(5)))
    scene.servo((0, 1, 0), "bottom", "extract")
    scene.servo((2, 1, 0), "bottom", "insert")
    scene.servo((4, 1, 0), "bottom", "insert")
    return scene


def networking(ctx: Context) -> Scene:
    """The smallest useful network: one extract servo, one insert servo."""
    scene = Scene(ctx, (3, 2, 1))
    scene.block((0, 0, 0), "barrel", facing="up", open="false")
    scene.block((2, 0, 0), "furnace", facing="south", lit="true")
    scene.cable(*((x, 1, 0) for x in range(3)))
    scene.servo((0, 1, 0), "bottom", "extract")
    scene.servo((2, 1, 0), "bottom", "insert")
    return scene


def auto_handled_output(ctx: Context) -> Scene:
    """A drawer with two stacks, the second one is taken by an extract servo."""
    scene = Scene(ctx, (3, 2, 1), yaw=-30)
    scene.drawer((0, 0, 0), "minecraft:stone", "minecraft:diamond")
    scene.cable((1, 0, 0), (2, 0, 0))
    scene.servo((1, 0, 0), "west", "extract")
    scene.display((2.5, 1.1, 0.5), "minecraft:diamond", scale=(0.6, 0.6, 0.6), yaw=150)
    return scene


SCENES = {
    "concepts": concepts,
    "first_network": first_network,
    "networking": networking,
    "auto_handled_output": auto_handled_output,
}


def crop(path: Path):
    """Removes the transparent borders."""
    image = Image.open(path).convert("RGBA")
    left, top, right, bottom = image.getbbox()
    image = image.crop((left - MARGIN, top - MARGIN, right + MARGIN, bottom + MARGIN))
    image.thumbnail((MAX_WIDTH, MAX_WIDTH), Image.Resampling.LANCZOS)
    image.save(path, optimize=True)


def beet_default(ctx: Context):
    OUTPUT.mkdir(parents=True, exist_ok=True)
    render = Render(ctx, default_render_size=RENDER_SIZE)
    for name, create_scene in SCENES.items():
        scene = create_scene(ctx)
        ctx.data.structures[f"itemio_docs:{name}"] = scene.structure()
        render.add_structure_task(
            f"itemio_docs:{name}",
            path_save=OUTPUT / f"{name}.png",
            display_option={
                "rotation": (scene.pitch, scene.yaw, 0),
                "scale": (ZOOM, ZOOM, ZOOM),
            },
        )
    render.run()
    for name in SCENES:
        crop(OUTPUT / f"{name}.png")
