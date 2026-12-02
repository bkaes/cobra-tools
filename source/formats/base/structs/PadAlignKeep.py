# START_GLOBALS
import logging

from generated.formats.base.structs.PadAlign import PadAlign

# END_GLOBALS


class PadAlignKeep(PadAlign):
	"""Like PadAlign, but writes back the bytes that were read if the padding size is unchanged.
	Used where the game stores small non-zero values in what is otherwise alignment padding."""

# START_CLASS

	def __init__(self, context, arg=0, template=None, set_default=True):
		super().__init__(context, arg, template, set_default=False)

	@classmethod
	def write_fields(cls, stream, instance):
		size = instance.get_pad(stream)
		if len(instance.data) != size:
			instance.data = cls._PAD * size
		stream.write(instance.data)
