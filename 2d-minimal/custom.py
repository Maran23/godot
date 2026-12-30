# SCons profile for 2D without physics and navigation.
# Whitelist: every module is off unless listed below, so new engine modules stay off after an update.

build_profile = "templates/2d-minimal/build.gdbuild"  # Unused classes
production = "yes"
debug_symbols = "no"

deprecated = "no"
minizip = "no"  # ZIP packs, ZIPReader/ZIPPacker
brotli = "no"  # WOFF2 fonts only, we use TTF and OTF
graphite = "no"  # SIL Graphite fonts
accesskit = "no"  # Screen reader support

disable_3d = "yes"
disable_xr = "yes"
disable_physics_2d = "yes"  # Also removes TouchScreenButton
disable_physics_3d = "yes"
disable_navigation_2d = "yes"  # AStarGrid2D still works
disable_navigation_3d = "yes"
# Not disable_advanced_gui: Tree needs TextEdit, LineEdit and PopupMenu.

modules_enabled_by_default = "no"
module_gdscript_enabled = "yes"
module_glslang_enabled = "yes"  # Runtime shader compilation for Vulkan
module_freetype_enabled = "yes"
module_text_server_adv_enabled = "yes"
module_svg_enabled = "yes"  # Icons of the default theme
module_webp_enabled = "yes"  # Lossless imported textures are stored as WebP
module_ogg_enabled = "yes"
module_vorbis_enabled = "yes"
module_interactive_music_enabled = "yes"  # AudioStreamPlaylist
module_noise_enabled = "yes"  # FastNoiseLite, NoiseTexture2D
module_mbedtls_enabled = "yes"  # CryptoKey, to check Google Play purchases
