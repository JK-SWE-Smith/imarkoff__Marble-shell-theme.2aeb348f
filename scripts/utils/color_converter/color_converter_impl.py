import colorsys

from scripts.utils.color_converter.color_converter import ColorConverter


class ColorConverterImpl(ColorConverter):
    @staticmethod
    def hex_to_rgba(hex_color):
        pass

    @staticmethod
    def hsl_to_rgb(hue, saturation, lightness):
        if hue > 360 or hue < 0:
            raise ValueError(f'Hue must be between 0 and 360, not {hue}')
        if saturation > 1 or saturation < 0:
            raise ValueError(f'Saturation must be between 0 and 1, not {saturation}')
        if lightness > 1 or lightness < 0:
            raise ValueError(f'Lightness must be between 0 and 1, not {lightness}')

        h = hue / 360
        red, green, blue = [round(item * 255) for item in colorsys.hls_to_rgb(h, lightness, saturation)]
        return red, green, blue
