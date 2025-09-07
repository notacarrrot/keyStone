import bpy
from .utils import get_sync_status

class KEYSTONE_PT_MainPanel(bpy.types.Panel):
    bl_label = "keyStone"
    bl_idname = "KEYSTONE_PT_MainPanel"
    bl_space_type = 'PROPERTIES'
    bl_region_type = 'WINDOW'
    bl_context = "render"

    @classmethod
    def poll(cls, context):
        return context.engine in {'CYCLES', 'BLENDER_EEVEE'}

    def draw(self, context):
        layout = self.layout
        scene = context.scene
        keystone_props = scene.keystone

        layout.prop(keystone_props, "manifest_path")
        
        status, icon = get_sync_status(context)
        layout.label(text=f"Status: {status}", icon=icon)
        
        layout.prop(keystone_props, "active_preset", text="Preset")

        row = layout.row(align=True)
        row.operator("keystone.apply_preset", text="Apply")
        row.operator("keystone.update_global", text="Update")
        row.operator("keystone.save_as_new", text="Save New")

        row = layout.row()
        row.prop(keystone_props, "auto_apply_on_open")
        row.prop(keystone_props, "auto_apply_before_render")


classes = (
    KEYSTONE_PT_MainPanel,
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)

def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)