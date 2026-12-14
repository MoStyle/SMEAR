# SPDX-FileCopyrightText: 2024 Jean Basset <jean.basset@inria.fr>

# SPDX-License-Identifier: CECILL-2.1


bl_info = {
	"name":"Smear",
	"author": "Jean Basset",
	"version": (1, 1, 5),
	"blender": (4,2,0),
	"category": "Animation",
}

_needs_reload = "bpy" in locals()

import bpy
from . import smear_control_panel 

def register():
	smear_control_panel.register()

def unregister():
	smear_control_panel.unregister()

if __name__ == "__main__":
	register()

if _needs_reload:
    import importlib
    module1 = importlib.reload(smear_control_panel)
    print("Add-on Reloaded")