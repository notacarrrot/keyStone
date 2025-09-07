import bpy

from . import utils
from . import properties
from . import ui_panel
from . import operators


bl_info = {
    "name": "KeyStone",
    "author": "R45 Designworks",
    "version": (1, 0),
    "blender": (2, 80, 0),
    "location": "Render Properties > Render Engine",
    "description": "KeyStone Render Engine",
    "warning": "",
    "doc_url": "",
    "category": "Render",
}

class KeyStoneRenderEngine(bpy.types.RenderEngine):
    bl_idname = "KEYSTONE"
    bl_label = "KeyStone"
    bl_use_preview = True

    def render(self, depsgraph):
        pass

class RENDER_PT_keystone_settings(bpy.types.Panel):
    bl_label = "KeyStone Settings"
    bl_space_type = 'PROPERTIES'
    bl_region_type = 'WINDOW'
    bl_context = "render"
    COMPAT_ENGINES = {'KEYSTONE'}

    @classmethod
    def poll(cls, context):
        return context.engine in cls.COMPAT_ENGINES

    def draw(self, context):
        layout = self.layout
        scene = context.scene
        layout.label(text="No settings available yet.")


classes = (
    KeyStoneRenderEngine,
    RENDER_PT_keystone_settings,
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    
    properties.register()
    ui_panel.register()
    operators.register()


def unregister():
    operators.unregister()
    ui_panel.unregister()
    properties.unregister()

    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()