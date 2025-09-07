import bpy
from .utils import get_scene_render_settings, ManifestHandler, apply_preset
import subprocess
import sys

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
        if apply_preset(context):
            self.report({'INFO'}, f"Preset '{context.scene.keystone.active_preset}' applied.")
            return {'FINISHED'}
        else:
            self.report({'ERROR'}, "Failed to apply preset. Check settings.")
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


class KEYSTONE_OT_InstallDependencies(bpy.types.Operator):
    """Installs required Python packages for the addon"""
    bl_idname = "keystone.install_dependencies"
    bl_label = "Install Dependencies"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        required_packages = ["requests"] # Example package, can be expanded

        python_exe = sys.executable
        
        # Ensure pip is installed
        try:
            subprocess.check_call([python_exe, "-m", "ensurepip"])
        except subprocess.CalledProcessError:
            self.report({'ERROR'}, "Failed to ensure pip is installed.")
            return {'CANCELLED'}

        # Install packages
        for package in required_packages:
            try:
                subprocess.check_call([python_exe, "-m", "pip", "install", package])
                self.report({'INFO'}, f"Successfully installed {package}")
            except subprocess.CalledProcessError as e:
                self.report({'ERROR'}, f"Failed to install {package}: {e}")
                return {'CANCELLED'}

        self.report({'INFO'}, "All dependencies installed successfully.")
        return {'FINISHED'}


classes = (
    KEYSTONE_OT_SaveNewPreset,
    KEYSTONE_OT_ApplyPreset,
    KEYSTONE_OT_UpdatePreset,
    KEYSTONE_OT_InstallDependencies,
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)

def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
