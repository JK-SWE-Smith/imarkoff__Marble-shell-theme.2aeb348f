import colorsys

from scripts.utils.color_converter.color_converter import ColorConverter


class ColorConverterImpl(ColorConverter):
    @staticmethod
    def hex_to_rgba(hex_color):
        try:
            hex_color = hex_color.lstrip('#')

            # Handle shorthand hex colors (e.g., #fff)
            if len(hex_color) == 3:
                hex_color = ''.join([char * 2 for char in hex_color])

            # Add alpha channel if missing
            if len(hex_color) == 6:
                hex_color += "ff"

            # Validate the hex color
            int(hex_color, 16)

        except ValueError:
            raise ValueError(f'Error: Invalid HEX color code: #{hex_color}')

        else:
            return int(hex_color[0:2], 16), \
                int(hex_color[2:4], 16), \
                int(hex_color[4:6], 16), \
                int(hex_color[6:8], 16) / 255

    @staticmethod
    def hsl_to_rgb(hue, saturation, lightness):
        """TODO: Implement this function"""
        # Normalize inputs to 0-1 range
        # Handle both cases: 0-360/0-100 range or 0-1 range
        h = hue / 360.0 if hue > 1 else hue
        s = saturation / 100.0 if saturation > 1 else saturation
        l = lightness / 100.0 if lightness > 1 else lightness
    
        # Convert HLS to RGB using colorsys
        # Note: colorsys.hls_to_rgb takes (h, l, s) order
        r, g, b = colorsys.hls_to_rgb(h, l, s)
    
        # Convert to 0-255 range
        return int(r * 255), int(g * 255), int(b * 255)
