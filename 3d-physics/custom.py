# SCons profile for 3D with Jolt physics, without 2D physics and navigation.
# Whitelist: every module is off unless listed below, so new engine modules stay off after an update.

build_profile = "templates/3d-physics/build.gdbuild"  # Unused classes
production = "yes"
debug_symbols = "no"

deprecated = "no"
minizip = "no"  # ZIP packs, ZIPReader/ZIPPacker
brotli = "no"  # WOFF2 fonts only, we use TTF
graphite = "no"  # SIL Graphite fonts
accesskit = "yes"  # Screen reader support

disable_xr = "yes"
disable_physics_2d = "yes"
disable_navigation_2d = "yes"
disable_navigation_3d = "yes"

modules_enabled_by_default = "no"
module_gdscript_enabled = "yes"
module_jolt_physics_enabled = "yes"
module_glslang_enabled = "yes"  # Runtime shader compilation for Vulkan
module_freetype_enabled = "yes"
module_text_server_adv_enabled = "yes"
module_svg_enabled = "yes"  # Icons of the default theme
module_webp_enabled = "yes"  # Lossless imported textures are stored as WebP
module_ogg_enabled = "yes"
module_vorbis_enabled = "yes"
module_noise_enabled = "yes"  # FastNoiseLite
