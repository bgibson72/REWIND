# REWIND game project

Godot 4.8 project. Open `project.godot` in the Godot editor, or build the Mac app from any computer:

    godot --headless --path game --import
    godot --headless --path game --export-release macOS ../build/REWIND.zip

Run both from the repository root, with the 4.8 macOS export template installed. Create `build/` first.

`art/store_main.png` is rendered at 3840x2160 from `../art/store_main.svg`, which `../art/store_main.py` generates.
