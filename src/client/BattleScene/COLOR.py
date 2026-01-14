class Color:
    # Predefined colors (can be expanded)
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)
    BLUE = (0, 0, 255)
    YELLOW = (255, 255, 0)
    CYAN = (0, 255, 255)
    MAGENTA = (255, 0, 255)
    BLACK = (0, 0, 0)
    WHITE = (255, 255, 255)
    GRAY = (169, 169, 169)
    ORANGE = (255, 165, 0)
    PINK = (255, 192, 203)
    PURPLE = (128, 0, 128)

    def __init__(self, r, g, b):
        """
        Initializes the Color object with RGB values.
        :param r: Red component (0-255)
        :param g: Green component (0-255)
        :param b: Blue component (0-255)
        """
        self.set_color(r, g, b)

    def set_color(self, r, g, b):
        """
        Sets the RGB values for the color.
        :param r: Red component (0-255)
        :param g: Green component (0-255)
        :param b: Blue component (0-255)
        """
        if all(0 <= val <= 255 for val in [r, g, b]):
            self.r = r
            self.g = g
            self.b = b
        else:
            raise ValueError("RGB values must be between 0 and 255.")

    def __call__(self):
        """
        Returns the RGB values directly when the Color object is called.
        :return: tuple (r, g, b)
        """
        return self.r, self.g, self.b

    def __str__(self):
        """
        Returns a string representation of the color.
        :return: A string representing the RGB color.
        """
        return f"RGB({self.r}, {self.g}, {self.b})"

    def to_hex(self):
        """
        Converts the RGB color to a hex string.
        :return: Hex string representation of the color.
        """
        return f"#{self.r:02X}{self.g:02X}{self.b:02X}"

    @classmethod
    def from_hex(cls, hex_str):
        """
        Creates a Color object from a hex string.
        :param hex_str: Hex string (e.g. "#FF5733")
        :return: Color object
        """
        hex_str = hex_str.lstrip('#')
        if len(hex_str) != 6:
            raise ValueError("Hex string must be 6 characters long.")
        r = int(hex_str[0:2], 16)
        g = int(hex_str[2:4], 16)
        b = int(hex_str[4:6], 16)
        return cls(r, g, b)

    @classmethod
    def get_color(cls, color_name):
        """
        Returns a predefined color by its name.
        :param color_name: Name of the color (e.g. 'RED', 'GREEN', 'BLUE')
        :return: Color object
        """
        color_dict = {
            'RED': cls(*cls.RED),
            'GREEN': cls(*cls.GREEN),
            'BLUE': cls(*cls.BLUE),
            'YELLOW': cls(*cls.YELLOW),
            'CYAN': cls(*cls.CYAN),
            'MAGENTA': cls(*cls.MAGENTA),
            'BLACK': cls(*cls.BLACK),
            'WHITE': cls(*cls.WHITE),
            'GRAY': cls(*cls.GRAY),
            'ORANGE': cls(*cls.ORANGE),
            'PINK': cls(*cls.PINK),
            'PURPLE': cls(*cls.PURPLE),
        }
        try:
            return color_dict[color_name.upper()]
        except KeyError:
            raise ValueError(f"Color '{color_name}' not found in predefined colors.")

