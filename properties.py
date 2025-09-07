import bpy
from .utils import get_presets_enum

class KeystoneProperties(bpy.types.PropertyGroup):
    manifest_path: bpy.props.StringProperty(
        name="Manifest File",
        description="Path to the render settings manifest file",
        subtype='FILE_PATH',
    )
    auto_apply_on_open: bpy.props.BoolProperty(
        name="Auto Apply on Open",
        description="Automatically apply the preset when the blend file is opened",
        default=True,
    )
    auto_apply_before_render: bpy.props.BoolProperty(
        name="Auto Apply before Render",
        description="Automatically apply the preset before rendering",
        default=True,
    )
    active_preset: bpy.props.EnumProperty(
        name="Active Preset",
        description="The currently active preset",
        items=get_presets_enum,
    )


classes = (
    KeystoneProperties,
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.Scene.keystone = bpy.props.PointerProperty(type=KeystoneProperties)


def unregister():
    del bpy.types.Scene.keystone
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
