import colorsys

from scripts.utils.color_converter.color_converter import ColorConverter


import colorsys

from scripts.utils.color_converter.color_converter import ColorConverter


class ColorConverterImpl(ColorConverter):

    @staticmethod
    def hex_to_rgba(hex_color):
        """TODO: Implement this function"""
        # Remove '#' if present
        hex_color = hex_color.lstrip('#')
        
        # Convert hex to RGB (0-255)
        rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        
        # Return RGBA with alpha = 1.0
        return rgb + (1.0,)

    @staticmethod
    def hsl_to_rgb(hue, saturation, lightness):
        """TODO: Implement this function"""
        # colorsys.hls_to_rgb takes (h, l, s) order - note it's HLS not HSL
        return colorsys.hls_to_rgb(hue, lightness, saturation)
