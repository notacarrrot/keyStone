import bpy
from bpy.app.handlers import persistent
from .utils import apply_preset

@persistent
def auto_apply_on_load(dummy):
    """
    Applies the selected preset to the scene when a file is loaded.
    """
    context = bpy.context
    if context.scene:
        keystone_props = context.scene.keystone
        if keystone_props.auto_apply_on_open:
            apply_preset(context)

@persistent
def auto_apply_before_render(scene, depsgraph):
    """
    Applies the selected preset to the scene before rendering.
    """
    context = bpy.context
    if context.scene:
        keystone_props = context.scene.keystone
        if keystone_props.auto_apply_before_render:
            apply_preset(context)
