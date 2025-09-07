import bpy
from .utils import get_scene_render_settings, set_scene_render_settings, ManifestHandler

class KEYSTONE_OT_SaveNewPreset(bpy.types.Operator):
    """Saves the current render settings as a new preset"""
    bl_idname = "keystone.save_as_new"
    bl_label = "Save as New Preset"
    bl_options = {'REGISTER', 'UNDO'}

    preset_name: bpy.props.StringProperty(
        name="Preset Name",
        description="The name for the new preset",
        default="New Preset",
    )

    def execute(self, context):
        scene = context.scene
        keystone_props = scene.keystone
        manifest_path = keystone_props.manifest_path

        if not manifest_path:
            self.report({'ERROR'}, "Manifest file path is not set.")
            return {'CANCELLED'}

        # Get current settings
        current_settings = get_scene_render_settings(scene)

        # Save the preset
        manifest_handler = ManifestHandler(manifest_path)
        manifest_handler.add_preset(self.preset_name, current_settings)

        self.report({'INFO'}, f"Preset '{self.preset_name}' saved.")
        return {'FINISHED'}

    def invoke(self, context, event):
        wm = context.window_manager
        return wm.invoke_props_dialog(self)


class KEYSTONE_OT_ApplyPreset(bpy.types.Operator):
    """Applies the selected preset to the scene"""
    bl_idname = "keystone.apply_preset"
    bl_label = "Apply Preset"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        scene = context.scene
        keystone_props = scene.keystone
        manifest_path = keystone_props.manifest_path
        active_preset = keystone_props.active_preset

        if not manifest_path:
            self.report({'ERROR'}, "Manifest file path is not set.")
            return {'CANCELLED'}
        
        if active_preset == 'NONE':
            self.report({'ERROR'}, "No preset selected.")
            return {'CANCELLED'}

        manifest_handler = ManifestHandler(manifest_path)
        manifest_data = manifest_handler.read_manifest()

        if manifest_data and 'presets' in manifest_data:
            preset_settings = manifest_data['presets'].get(active_preset)
            if preset_settings:
                set_scene_render_settings(scene, preset_settings)
                self.report({'INFO'}, f"Preset '{active_preset}' applied.")
                return {'FINISHED'}

        self.report({'ERROR'}, f"Preset '{active_preset}' not found in manifest.")
        return {'CANCELLED'}


class KEYSTONE_OT_UpdatePreset(bpy.types.Operator):
    """Updates the selected preset with the current scene settings"""
    bl_idname = "keystone.update_global"
    bl_label = "Update Preset"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        scene = context.scene
        keystone_props = scene.keystone
        manifest_path = keystone_props.manifest_path
        active_preset = keystone_props.active_preset

        if not manifest_path:
            self.report({'ERROR'}, "Manifest file path is not set.")
            return {'CANCELLED'}

        if active_preset == 'NONE':
            self.report({'ERROR'}, "No preset selected to update.")
            return {'CANCELLED'}

        # Get current settings
        current_settings = get_scene_render_settings(scene)

        # Save/overwrite the preset
        manifest_handler = ManifestHandler(manifest_path)
        manifest_handler.add_preset(active_preset, current_settings)

        self.report({'INFO'}, f"Preset '{active_preset}' updated.")
        return {'FINISHED'}


classes = (
    KEYSTONE_OT_SaveNewPreset,
    KEYSTONE_OT_ApplyPreset,
    KEYSTONE_OT_UpdatePreset,
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)

def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
