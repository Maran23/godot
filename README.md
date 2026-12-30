# Export templates

Small Godot web export templates, one folder each:

- `2d`: 2D with physics, no 3D, navigation or XR

A folder holds `custom.py` (SCons options, modules are a whitelist) and `build.gdbuild` (engine classes to leave out).

A push to `templates` builds them from the Godot tag in `web_templates.yml` and puts `<folder>_web.tpz` on the release `templates-<tag>`. A game loads it in its `ci.yml` through `godot_export_templates_download_url`.

- **New template:** add a folder and its name to `matrix.template`.
- **New Godot version:** change `GODOT_VERSION` and `EM_VERSION`, push, then change the URL in the games.
- **A game needs more of the engine:** remove the class from `build.gdbuild` or enable the module in `custom.py`. A missing class only shows when the game runs, so play the web build.
