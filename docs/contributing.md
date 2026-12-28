# Contributing

Contributions are always welcome!

## Setup

The project uses [uv](https://docs.astral.sh/uv/) to manage its dependencies.

```bash
git clone https://github.com/edayot/ItemIO.git
cd ItemIO
uv sync
```

## Datapack

The datapack is compiled with [beet](https://mcbeet.dev), and written in [bolt](https://github.com/mcbeet/bolt).

```bash
# Build the datapack in build/
uv run beet

# Build it again at each change
uv run beet watch
```

## Tests

The tests use [ward](https://github.com/mcbookshelf/ward/), which also measures the coverage.

```bash
# Run the tests
uv run beet test

# With coverage
uv run beet test --coverage --coverage-report html
```

Everything that is only used by the tests (functions, structures, helpers) is in the namespace `itemio_test`. The release builds remove it
(`-s meta.airdox_.release=true`, see `airdox_.remove_test_namespace`).

## Documentation

The documentation is in `docs/`, and is built with [Zensical](https://zensical.org).

```bash
# Serve it on http://localhost:8000, with live reload
uv run --group docs zensical serve

# Build it like the CI, where a broken link is an error
uv run --group docs zensical build --clean --strict
```

Each pull request is built, and gets a comment with a link to a **preview** of the documentation. The preview is updated at each push, and
removed when the pull request is closed. The site itself is updated when the pull request is merged.

The 3D images are rendered by [model_resolver](https://github.com/edayot/model_resolver) from the scenes in `renders/render_docs.py`.
Each function of `SCENES` makes one image: to add an image, add a function. The images are committed, render them again when you change a
scene.

```bash
# Render the images in docs/assets/renders/
uv run --group renders beet -p renders/beet.yaml

# On a machine without a display
PYOPENGL_PLATFORM=egl uv run --group renders beet -p renders/beet.yaml
```

Some conventions:

- The commands use the syntax of bolt, with `mcfunction` as the language of the code block.
- Links between pages are relative and point to the `.md` file, so that the build can check them.
- Don't rename the files: their URLs are used by the README, the releases and other projects.

## Benchmarks

The performance is measured with the command `/stopwatch`, in ward tests that are separate from the normal tests (`bench/datapack`, built
with `beet-bench.yaml`). Each benchmark runs an operation `n` times per round, reports one line per round in the server log, and
checks the final state, so that a benchmark that does less work fails instead of looking faster.

```bash
# Run the benchmarks
uv run python bench/run.py

# Compare with a saved run, and save the new one
uv run python bench/run.py --compare baseline-1.8.1 --save my-change

# Design prototypes (not part of the comparison)
uv run python bench/run.py --selector 'itemio_test:proto/*'
```

The results are stored in `bench/results/`. The stopwatch has a resolution of one millisecond, and the noise between two runs is around
±10%: only compare the medians, and ignore small differences.
