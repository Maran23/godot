# Export templates

Small Godot export templates, one folder each. None has navigation (`AStarGrid2D` still works) or XR.

| Template          | Has                           | Games |
|-------------------|-------------------------------|-------|
| `2d-minimal`      | 2D only                       | Dikker, Merge House, Car Factory, Fly or Quit, L1F3H4CK |
| `2d-minimal-enet` | 2D, ENet multiplayer          | Dorr |
| `2d-physics`      | 2D, 2D physics                | Bubble Hell, Eygon, Fishermans Filet, Root-Survivor, Space Heist |
| `3d-physics`      | 3D, 3D physics (Jolt)         | Hyperlancer |

`TouchScreenButton` needs a template with 2D physics, `VirtualJoystick` does not.

- `custom.py`: SCons options, modules are a whitelist.
- `build.gdbuild`: engine classes to leave out. The list only saves size: a game uses any class it needs, a disabled one is taken off the list and the template is rebuilt.
- `check_classes.py <template> <project>`: lists the classes a project uses that the template leaves out. Run it before every release. It misses classes only reached through a return type (`get_world_2d()` needs `World2D`) and missing modules, those show up as an error when the game runs.

## Fork

The templates are built from the branch `4.8-minimal`: Godot `4.8-stable` plus the few fixes our games need, one commit each.

| Fix | Why | Until |
|-----|-----|-------|
| Batching with different `modulate` | Compatibility renderer (web): one draw call instead of one per color | [#127068](https://github.com/godotengine/godot/pull/127068) is released |
| `Slider` reads touch events | Works without an emulated mouse, the base of the next fix | 4.9 ([#126553](https://github.com/godotengine/godot/pull/126553)) |
| `Slider` in a `ScrollContainer` | A swipe across it scrolls and keeps its value, a drag along it never scrolls | Godot has it, 4.9 does not |
| `FoldableContainer` folds on release | A swipe that starts on its title only scrolls | Godot has it. [#110876](https://github.com/godotengine/godot/pull/110876) lacks the scroll part |

- Only fixes of existing behavior, no new API: every project still opens and runs in the official Godot.
- The editor is the official one, so the fixes only work in an export. Checks that run in the editor binary cannot test them, the engine tests do (`tests/scene/`).

## Setup

This branch is a worktree in the Godot source, which has the version to build checked out:

```sh
git remote add fork https://github.com/Maran23/godot.git
git fetch origin --tags
git fetch fork
git switch 4.8-minimal
git worktree add templates templates
echo /templates >> .git/info/exclude
```

Tools:

```sh
sudo pacman -S --needed scons
sudo pacman -S --needed emscripten      # Only for Web
sudo pacman -S --needed mingw-w64-gcc   # Only for Windows
```

Once per Godot version, from the root of the Godot source:

```sh
python misc/scripts/install_accesskit.py       # Screen reader support
python misc/scripts/install_swappy_android.py  # Frame pacing on Android
```

## Build

From the root of the Godot source, here for `2d-minimal`:

```sh
# bin/godot.linuxbsd.template_release.x86_64
scons profile=templates/2d-minimal/custom.py platform=linuxbsd target=template_release

# bin/android_source.zip. Android uses the Mobile renderer, so Forward+ is off.
export ANDROID_HOME=~/dev/sdk/android
export JAVA_HOME=~/dev/sdk/java/java21
# The debug library is needed for debug exports and one-click deploy, the last command packs both.
scons profile=templates/2d-minimal/custom.py platform=android arch=arm64 target=template_debug forward_plus_renderer=no
scons profile=templates/2d-minimal/custom.py platform=android arch=arm64 target=template_release forward_plus_renderer=no generate_android_binaries=yes

# bin/godot.web.template_release.wasm32.nothreads.zip
export PATH="/usr/lib/emscripten:$PATH"
scons profile=templates/2d-minimal/custom.py platform=web target=template_release threads=no

# bin/godot.windows.template_release.x86_64.exe, Vulkan with OpenGL as fallback
scons profile=templates/2d-minimal/custom.py platform=windows arch=x86_64 target=template_release d3d12=no angle=no
```

## Use

Copy the results to `~/programs/godot/templates/<template>/`, link that folder as `.templates` in the game and set them in the export preset:

- Linux, Web, Windows: `custom_template/release`
- Android: `gradle_build/android_source_template`, then Project > Install Android Build Template

## Web builds on GitHub

A push to `templates` builds the templates in `matrix.template` for web from the branch in `web_templates.yml` (push that one first) and puts `<template>_web.tpz` on the release `templates-<tag>`. A game loads it in its `ci.yml` through `godot_export_templates_download_url`.

A game caches its template by that URL. After a rebuild delete it, or the game keeps the old one: `gh cache delete godot-templates-<url> -R Maran23/<game>`.

## Changes

- **New template:** add a folder. For a web build also add its name to `matrix.template`.
- **A game needs more of the engine:** take the class off `build.gdbuild` or add `module_<name>_enabled = "yes"` to `custom.py` (names: `ls modules` in the Godot source).
- **Regenerate the unused classes:** in one game of the template, Project > Tools > Engine Compilation Configuration Editor, Detect from Project, save it over the template's `build.gdbuild`. Then run `check_classes.py` on its other games and take what they use off the list.
- **New Godot version:**
  1. `git diff <old>-stable <new>-stable -- SConstruct platform/*/detect.py modules/*/config.py` for new and renamed options. SCons ignores unknown ones silently.
  2. Branch `<new>-minimal` off the new tag, cherry-pick the fixes Godot does not have yet and update the table in Fork.
  3. Repeat the step per Godot version of Setup, regenerate the unused classes.
  4. Try a slider and a foldable in a scrolling list on the phone.
  5. Change `GODOT_VERSION`, `GODOT_BRANCH` and `EM_VERSION` in `web_templates.yml`, push, then change the URL in the games.

## Decisions

- `optimize` and `lto` stay on Godot's defaults. Android 4.8 arm64: `speed` 36.7 MB, `speed_trace` 35.1 MB, official 65.2 MB. LTO makes it 2 to 3 MB bigger.
- `text_server_adv`: proper kerning and ligatures.
- `CPUParticles2D` stays off, use `GPUParticles2D`.
