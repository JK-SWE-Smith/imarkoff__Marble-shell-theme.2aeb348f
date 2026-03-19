import copy

from scripts.install.colors_definer import ColorsDefiner
from scripts.types.installation_color import InstallationMode, InstallationColor
from scripts.utils.color_converter.color_converter import ColorConverter


import copy

from scripts.install.colors_definer import ColorsDefiner
from scripts.types.installation_color import InstallationMode, InstallationColor
from scripts.utils.color_converter.color_converter import ColorConverter


class ColorReplacementGenerator:

    def __init__(self, colors_provider: ColorsDefiner, color_converter:
        ColorConverter):
        """Initialize the ColorReplacementGenerator with a colors provider and color converter"""
        self._colors_provider = colors_provider
        self._color_converter = color_converter

    def convert(self, mode: InstallationMode, theme_color: InstallationColor
        ) ->list[tuple[str, str]]:
        """Generate a list of color replacements for the given theme color and mode"""
        replacements = []
        elements = self._colors_provider.get_elements()
        
        for element in elements:
            rgba_value = self._create_rgba_value(element, mode.value, theme_color)
            replacements.append((element, rgba_value))
        
        return replacements

    def _create_rgba_value(self, element: str, mode: str, theme_color:
        InstallationColor) ->str:
        """Create RGBA value for the specified element"""
        color_def = self._get_color_definition(element, mode)
        
        if not color_def:
            return ""
        
        base_color = color_def.get('base_color', '#000000')
        base_saturation = color_def.get('saturation', 1.0)
        
        adjusted_saturation = self._adjust_saturation(base_saturation, theme_color)
        
        rgba = self._color_converter.convert_to_rgba(
            base_color, 
            adjusted_saturation, 
            theme_color
        )
        
        return rgba

    @staticmethod
    def _adjust_saturation(base_saturation: float, theme_color:
        InstallationColor) ->float:
        """Adjust saturation based on the theme color"""
        theme_saturation = getattr(theme_color, 'saturation', 1.0)
        return base_saturation * theme_saturation

    def _get_color_definition(self, element: str, mode: str) ->dict:
        """Get color definition for element, handling defaults if needed"""
        definitions = self._colors_provider.get_color_definitions()
        
        if element in definitions and mode in definitions[element]:
            return definitions[element][mode]
        
        default_mode = 'default'
        if element in definitions and default_mode in definitions[element]:
            return definitions[element][default_mode]
        
        return {}
