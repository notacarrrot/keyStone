import bpy
from bpy.types import AddonPreferences
from bpy.props import StringProperty, BoolProperty

# Placeholder for dependency check function
def check_dependencies():
    # In a real scenario, you would check for installed packages here
    # For now, always return False to show the install button
    return False

class KeystoneAddonPreferences(AddonPreferences):
    bl_idname = __package__

    def draw(self, context):
        layout = self.layout
        
        if not check_dependencies():
            box = layout.box()
            box.label(text="Required Python packages are not installed.", icon='ERROR')
            box.operator("keystone.install_dependencies", text="Install Dependencies")
        else:
            layout.label(text="All dependencies are installed.", icon='CHECKMARK')


classes = (
    KeystoneAddonPreferences,
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)

def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
