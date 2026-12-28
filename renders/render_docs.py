"""Renders the 3D images of the documentation with model_resolver.

The cables and the servos use the models of https://github.com/edayot/technicalutils,
the drawer uses the one of https://github.com/edayot/SimpleDrawer.

Each function of `SCENES` makes one image. To add one, write a function that returns a `Scene`.
"""

from copy import deepcopy
from collections.abc import Callable
from dataclasses import dataclass, field
from math import cos, radians, sin, sqrt
from pathlib import Path
from tempfile import TemporaryDirectory

from beet import Context, ItemModel, Model, Structure
from model_resolver import Render
from nbtlib import Compound, Double, Float, Int, List, String
from PIL import Image, ImageDraw, ImageFont

OUTPUT = Path(__file__).parent.parent / "docs" / "assets" / "renders"
RENDER_SIZE = 1400
MARGIN = 8

# model_resolver 2.0.0 draws the blocks half a block too low on every axis, but not the entities.
# Move the entities with the blocks, and the center of the view too (it is half of the size).
ENTITY_OFFSET = -0.5
SIZE_OFFSET = -1

Position = tuple[int, int, int]

SIDES: dict[str, Position] = {
    "top": (0, 1, 0),
    "bottom": (0, -1, 0),
    "north": (0, 0, -1),
    "south": (0, 0, 1),
    "west": (-1, 0, 0),
    "east": (1, 0, 0),
}

# The value of each side in the score of a cable, see docs/networking/cables.md
SIDE_VALUES = {"top": 1, "bottom": 2, "north": 4, "south": 8, "west": 16, "east": 32}
SIDE_NAMES = {"top": "Up", "bottom": "Down"}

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

    def servo(self, pos: Position, side: str, kind: str):
        """A servo in the block of a cable, attached to the container on this side."""
        self.servos[pos, side] = kind

    def item(self, pos: tuple[float, float, float], item: str, size: float = 0.6):
        """An item that floats, turned towards the camera."""
        self.display(pos, item, scale=(size, size, size), yaw=180 + self.yaw)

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

    def connections(self, pos: Position) -> list[str]:
        """The connected sides of a cable."""
        return [
            side
            for side in SIDES
            if neighbor(pos, side) in self.cables or (pos, side) in self.servos
        ]

    def cable_model(self, sides: list[str]) -> str:
        """The model of a cable, with only the arms of its connected sides."""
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

    def display_option(self) -> dict[str, tuple[float, float, float]]:
        """The camera, zoomed to show the whole structure."""
        x, y, z = self.size
        yaw, pitch = radians(abs(self.yaw)), radians(self.pitch)
        width = x * cos(yaw) + z * sin(yaw)
        height = y * cos(pitch) + (x * sin(yaw) + z * cos(yaw)) * sin(pitch)
        # the view is 16 blocks wide without zoom, and the zoom is 4 at most
        zoom = min(4, 15 / max(width, height))
        return {"rotation": (self.pitch, self.yaw, 0), "scale": (zoom, zoom, zoom)}

    def structure(self) -> Structure:
        for ((x, y, z), side), kind in self.servos.items():
            self.display(
                (x + 0.5, y + 0.5, z + 0.5),
                self.item_model(
                    f"technicalutils:item/servo/{kind}"
                    + ("_connected" if (x, y, z) in self.cables else "")
                ),
                rotation=SERVO_ROTATIONS[side],
                yaw=0,
            )
        for pos in sorted(self.cables, key=self.nearness):
            x, y, z = pos
            self.display((x + 0.5, y + 0.5, z + 0.5), self.cable_model(self.connections(pos)))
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
                size=List[Int](Int(x + SIZE_OFFSET) for x in self.size),
                palette=List[Compound](palette),
                blocks=List[Compound](blocks),
                entities=List[Compound](self.entities),
            )
        )


def concepts(ctx: Context) -> Scene:
    """Two networks: a barrel fills a furnace, then the furnace fills a custom container."""
    # low enough to see the servo under the furnace
    scene = Scene(ctx, (5, 3, 1), pitch=12)
    scene.block((0, 1, 0), "barrel", facing="up", open="false")
    scene.block((2, 1, 0), "furnace", facing="south", lit="true")
    scene.drawer((4, 0, 0), "minecraft:iron_ingot")
    scene.cable((0, 2, 0), (1, 2, 0), (2, 2, 0))
    scene.servo((0, 2, 0), "bottom", "extract")
    scene.servo((2, 2, 0), "bottom", "insert")
    scene.cable((2, 0, 0), (3, 0, 0))
    scene.servo((2, 0, 0), "top", "extract")
    scene.servo((3, 0, 0), "east", "insert")
    return scene


def first_container(ctx: Context) -> Scene:
    """The test of the first tutorial: a hopper above the container, another one below."""
    scene = Scene(ctx, (1, 4, 1))
    scene.display((0.25, 3.3, 0.35), "minecraft:dirt", scale=(0.3, 0.3, 0.3))
    scene.display((0.75, 3.3, 0.65), "minecraft:stone", scale=(0.3, 0.3, 0.3))
    scene.block((0, 2, 0), "hopper", facing="down", enabled="true")
    scene.block((0, 1, 0), "barrel", facing="north", open="false")
    scene.block((0, 0, 0), "hopper", facing="down", enabled="true")
    return scene


def first_network(ctx: Context) -> Scene:
    """What the function of the tutorial places, with models."""
    scene = Scene(ctx, (4, 1, 1), yaw=7)
    scene.block((0, 0, 0), "barrel", facing="north", open="false")
    scene.cable((1, 0, 0), (2, 0, 0))
    scene.block((3, 0, 0), "barrel", facing="north", open="false")
    scene.servo((1, 0, 0), "west", "extract")
    scene.servo((2, 0, 0), "east", "insert")
    return scene


def furnace_sides(ctx: Context) -> Scene:
    """The slots of a furnace depend on the side: item to smelt, fuel, result."""
    scene = Scene(ctx, (3, 4, 1))
    scene.item((1.5, 3.3, 0.5), "minecraft:raw_iron", size=0.5)
    scene.block((1, 2, 0), "hopper", facing="down", enabled="true")
    scene.item((0.5, 2.3, 0.5), "minecraft:coal", size=0.5)
    scene.block((0, 1, 0), "hopper", facing="east", enabled="true")
    scene.block((1, 1, 0), "furnace", facing="south", lit="true")
    scene.block((1, 0, 0), "hopper", facing="down", enabled="true")
    scene.item((2.35, 0.4, 1), "minecraft:iron_ingot", size=0.5)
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


def sorting(ctx: Context) -> Scene:
    """One extract servo, and three drawers with a different item."""
    items = ["minecraft:diamond", "minecraft:gold_ingot", "minecraft:iron_ingot"]
    scene = Scene(ctx, (7, 2, 1))
    scene.block((0, 0, 0), "barrel", facing="up", open="false")
    scene.servo((0, 1, 0), "bottom", "extract")
    scene.cable(*((x, 1, 0) for x in range(7)))
    for i, item in enumerate(items):
        scene.drawer((2 + 2 * i, 0, 0), item)
        scene.servo((2 + 2 * i, 1, 0), "bottom", "insert")
    return scene


def one_network(ctx: Context, *removed: int) -> Scene:
    """A line of cables between two barrels, without the removed ones."""
    scene = Scene(ctx, (5, 2, 1))
    for x, kind in ((0, "extract"), (4, "insert")):
        scene.block((x, 0, 0), "barrel", facing="up", open="false")
        scene.servo((x, 1, 0), "bottom", kind)
    scene.cable(*((x, 1, 0) for x in range(5) if x not in removed))
    return scene


def two_networks(ctx: Context) -> Scene:
    return one_network(ctx, 2)


def auto_handled_output(ctx: Context) -> Scene:
    """A drawer with two stacks, a network only takes the second one."""
    scene = Scene(ctx, (4, 2, 1), yaw=-20)
    scene.drawer((0, 0, 0), "minecraft:stone", "minecraft:diamond")
    scene.cable((1, 0, 0), (2, 0, 0))
    scene.servo((1, 0, 0), "west", "extract")
    scene.servo((2, 0, 0), "east", "insert")
    scene.block((3, 0, 0), "barrel", facing="up", open="false")
    scene.item((2, 1.1, 0.5), "minecraft:diamond")
    return scene


def servo_state(kind: str, connected: bool):
    """A servo on a barrel, with a cable when it is connected."""

    def create(ctx: Context) -> Scene:
        scene = Scene(ctx, (1, 2, 1))
        scene.block((0, 0, 0), "barrel", facing="up", open="false")
        scene.servo((0, 1, 0), "bottom", kind)
        if connected:
            scene.cable((0, 1, 0))
        return scene

    return create


SCENES: dict[str, Callable[[Context], Scene]] = {
    "concepts": concepts,
    "first_container": first_container,
    "first_network": first_network,
    "furnace_sides": furnace_sides,
    "networking": networking,
    "sorting": sorting,
    "one_network": one_network,
    "two_networks": two_networks,
    "auto_handled_output": auto_handled_output,
    "servo_insert": servo_state("insert", False),
    "servo_insert_connected": servo_state("insert", True),
    "servo_extract": servo_state("extract", False),
    "servo_extract_connected": servo_state("extract", True),
}


def cable_state(ctx: Context, score: int) -> Scene:
    """A cable, with the connections of this score."""
    scene = Scene(ctx, (1, 1, 1))
    sides = [side for side, value in SIDE_VALUES.items() if score & value]
    scene.display((0.5, 0.5, 0.5), scene.cable_model(sides))
    return scene


def cable_frame(path: Path, score: int) -> Image.Image:
    """The render of a cable, above its connected sides and its score."""
    frame = Image.new("RGBA", (600, 660))
    cable = Image.open(path).convert("RGBA")
    # the zoom is limited to 4, the cable only fills the center of the image
    left, top = (cable.width - 470) // 2, (cable.height - 470) // 2
    cable = cable.crop((left, top, left + 470, top + 470))
    frame.alpha_composite(cable, ((frame.width - cable.width) // 2, 0))
    draw = ImageDraw.Draw(frame)
    font = ImageFont.load_default(30)

    def pill(x: int, y: int, width: int, text: str, fill: str | None, color: str):
        box = (x, y, x + width, y + 52)
        draw.rounded_rectangle(box, 26, fill=fill, outline=fill or color, width=2)
        draw.text((x + width / 2, y + 26), text, fill=color, font=font, anchor="mm")

    # these colors are readable on a light and on a dark background
    for i, (side, value) in enumerate(SIDE_VALUES.items()):
        connected = bool(score & value)
        pill(
            20 + 190 * (i // 2),
            480 + 62 * (i % 2),
            180,
            f"{SIDE_NAMES.get(side, side.title())} {value}",
            fill="#a0dfb7" if connected else None,
            color="#1c1b22" if connected else "#85838f",
        )
    pill(20, 604, 560, f"Score {score}", fill="#3b3741", color="#ffffff")
    return frame


def crop(path: Path):
    """Removes the transparent borders."""
    image = Image.open(path).convert("RGBA")
    left, top, right, bottom = image.getbbox()
    image = image.crop((left - MARGIN, top - MARGIN, right + MARGIN, bottom + MARGIN))
    image.save(path, optimize=True)


def beet_default(ctx: Context):
    OUTPUT.mkdir(parents=True, exist_ok=True)
    render = Render(ctx, default_render_size=RENDER_SIZE)

    def add(name: str, scene: Scene, path: Path, render_size: int = RENDER_SIZE):
        ctx.data.structures[f"itemio_docs:{name}"] = scene.structure()
        render.add_structure_task(
            f"itemio_docs:{name}",
            path_save=path,
            render_size=render_size,
            display_option=scene.display_option(),
        )

    # only one connection changes between two frames (Gray code)
    scores = [i ^ (i >> 1) for i in range(64)]

    with TemporaryDirectory() as directory:
        frames = {score: Path(directory) / f"{score}.png" for score in scores}
        for name, create_scene in SCENES.items():
            add(name, create_scene(ctx), OUTPUT / f"{name}.png")
        for score, path in frames.items():
            add(f"cable_{score}", cable_state(ctx, score), path, render_size=1150)
        render.run()

        for name in SCENES:
            crop(OUTPUT / f"{name}.png")
        images = [cable_frame(frames[score], score) for score in scores]
        images[0].save(
            OUTPUT / "cable_states.webp",
            save_all=True,
            append_images=images[1:],
            duration=700,
            loop=0,
            lossless=True,
            method=6,
        )
