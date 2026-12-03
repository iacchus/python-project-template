import json
import os

DEBUG = True if os.environ.get("DEBUG") else False

from wand.image import Image
from wand.drawing import Drawing
#  from wand.color import Color
from wand.image import PAPERSIZE_MAP

from .misc import (
        ATTRIBUTES,
        create_filename,
        is_pair,
        )

from .functions import (
        get_line_size,
        get_square_size,
        get_max_lines,
        )

from .functions import (
        get_square_geometry,
        get_circle_geometry,
        get_random_dot_geometry,
        )

from .misc import (
        resolve_options
        )

from .defaults import (
    BASE_DEFAULTS,
)


class DrawingTemplatesGenerator:

    width: int


    def __init__(self,
                 width=None,
             ):

        # jic I forget adding a param below after adding an option
        params = {k: v for k, v in locals().items() if k != "self"}
        resolved_params = resolve_options(**params)

        resolved = resolve_options(
                 width=width,
             )

        resolved.update(resolved_params)

        for key, value in resolved.items():
            setattr(self, key, value)


    def generate_attribute_dict(self):
        self.attribute_dict = { key: getattr(self, key) for key in BASE_DEFAULTS }

        return self.attribute_dict

