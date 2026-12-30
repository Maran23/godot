# SCons profile for a small 2D web export template, with this branch checked out as templates/ in the Godot source.
# Whitelist: every module is off unless listed below, so new engine modules stay off after an update.

build_profile = "templates/2d/build.gdbuild"  # Unused classes
production = "yes"
debug_symbols = "no"

deprecated = "yes"  # Color8()
minizip = "no"  # ZIP packs, ZIPReader/ZIPPacker
brotli = "no"  # WOFF2 fonts only, we use TTF and OTF
graphite = "no"  # SIL Graphite fonts

disable_3d = "yes"
disable_xr = "yes"
disable_physics_3d = "yes"
disable_navigation_2d = "yes"
disable_navigation_3d = "yes"

modules_enabled_by_default = "no"
module_gdscript_enabled = "yes"
module_godot_physics_2d_enabled = "yes"
module_freetype_enabled = "yes"
module_text_server_adv_enabled = "yes"
module_svg_enabled = "yes"  # Icons of the default theme
module_webp_enabled = "yes"  # Lossless imported textures are stored as WebP
module_ogg_enabled = "yes"
module_vorbis_enabled = "yes"
module_interactive_music_enabled = "yes"  # AudioStreamSynchronized
module_noise_enabled = "yes"  # FastNoiseLite
