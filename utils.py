import bpy
import json
import os

def get_scene_render_settings(scene):
    """
    Captures key properties from scene.render, scene.cycles, and scene.eevee 
    into a serializable dictionary for JSON storage.
    """
    render = scene.render
    cycles = scene.cycles
    eevee = scene.eevee
    image_settings = render.image_settings

    settings = {
        "render": {
            "resolution_x": render.resolution_x,
            "resolution_y": render.resolution_y,
            "resolution_percentage": render.resolution_percentage,
            "pixel_aspect_x": render.pixel_aspect_x,
            "pixel_aspect_y": render.pixel_aspect_y,
            "fps": render.fps,
            "frame_start": scene.frame_start,
            "frame_end": scene.frame_end,
            "frame_step": scene.frame_step,
            "filepath": render.filepath,
            "file_format": image_settings.file_format,
            "color_mode": image_settings.color_mode,
            "quality": image_settings.quality,
        },
        "cycles": {
            "samples": cycles.samples,
            "preview_samples": cycles.preview_samples,
            "use_denoising": cycles.use_denoising,
            "denoiser": cycles.denoiser,
            "device": cycles.device,
            "feature_set": cycles.feature_set,
        },
        "eevee": {
            "taa_render_samples": eevee.taa_render_samples,
            "use_gtao": eevee.use_gtao,
            "gtao_distance": eevee.gtao_distance,
            "use_ssr": eevee.use_ssr,
            "use_bloom": eevee.use_bloom,
        }
    }
    return settings


def set_scene_render_settings(scene, settings_dict):
    """
    Applies key-value pairs from a dictionary back to the scene's render, 
    cycles, and eevee settings, safely handling missing attributes.
    """
    
    # Process render settings
    if 'render' in settings_dict:
        render_settings = settings_dict['render']
        render_obj = scene.render
        image_settings_obj = render_obj.image_settings
        
        for key, value in render_settings.items():
            # Properties on scene
            if key in ('frame_start', 'frame_end', 'frame_step'):
                if hasattr(scene, key):
                    setattr(scene, key, value)
            # Properties on ImageFormatSettings
            elif key in ('file_format', 'color_mode', 'quality'):
                 if hasattr(image_settings_obj, key):
                    setattr(image_settings_obj, key, value)
            # Properties on RenderSettings
            else:
                if hasattr(render_obj, key):
                    setattr(render_obj, key, value)

    # Process cycles settings
    if 'cycles' in settings_dict and scene.cycles:
        cycles_settings = settings_dict['cycles']
        cycles_obj = scene.cycles
        for key, value in cycles_settings.items():
            if hasattr(cycles_obj, key):
                setattr(cycles_obj, key, value)

    # Process eevee settings
    if 'eevee' in settings_dict and scene.eevee:
        eevee_settings = settings_dict['eevee']
        eevee_obj = scene.eevee
        for key, value in eevee_settings.items():
            if hasattr(eevee_obj, key):
                setattr(eevee_obj, key, value)


class ManifestHandler:
    """
    Handles reading and writing of JSON manifest files.
    """
    def __init__(self, filepath):
        """
        Initializes the handler with a specific file path.
        """
        self.filepath = filepath

    def read_manifest(self):
        """
        Reads and parses the JSON manifest file.
        Returns the loaded data, or None if the file is not found or invalid.
        """
        if not os.path.exists(self.filepath):
            return None
        try:
            with open(self.filepath, 'r') as f:
                data = json.load(f)
            return data
        except json.JSONDecodeError:
            return None

    def write_manifest(self, data):
        """
        Writes data to the JSON manifest file.
        Creates the directory if it doesn't exist.
        """
        try:
            dirpath = os.path.dirname(self.filepath)
            if not os.path.exists(dirpath):
                os.makedirs(dirpath)
            with open(self.filepath, 'w') as f:
                json.dump(data, f, indent=4)
            return True
        except (IOError, TypeError):
            return False

    def add_preset(self, preset_name, settings_dict):
        """
        Adds a new preset to the manifest file.
        """
        manifest_data = self.read_manifest()
        if manifest_data is None:
            manifest_data = {"presets": {}}
        if 'presets' not in manifest_data:
            manifest_data['presets'] = {}
        manifest_data['presets'][preset_name] = settings_dict
        return self.write_manifest(manifest_data)


def get_presets_enum(self, context):
    """
    Callback function for EnumProperty to get the list of presets from the manifest.
    """
    items = []
    if context and context.scene:
        keystone_props = context.scene.keystone
        manifest_path = keystone_props.manifest_path

        if manifest_path and os.path.exists(manifest_path):
            manifest_handler = ManifestHandler(manifest_path)
            data = manifest_handler.read_manifest()
            if data and 'presets' in data:
                for preset_name in data['presets'].keys():
                    items.append((preset_name, preset_name, "")) # (identifier, name, description)
    
    if not items:
        items.append(("NONE", "No Presets Found", "No presets were found in the manifest file."))

    return items