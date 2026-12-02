import logging

from generated.formats.base.structs.PadAlign import PadAlign

from generated.base_struct import BaseStruct


class PadAlignKeep(PadAlign, BaseStruct):

	"""
	Grabs as many bytes as needed to align #ARG# bytes from the start of #TEMPLATE#, and writes them back unchanged
	"""

	__name__ = 'PadAlignKeep'


	@classmethod
	def _get_attribute_list(cls):
		yield from super()._get_attribute_list()

	@classmethod
	def _get_filtered_attribute_list(cls, instance, include_abstract=True):
		yield from super()._get_filtered_attribute_list(instance, include_abstract)

	def __init__(self, context, arg=0, template=None, set_default=True):
		super().__init__(context, arg, template, set_default=False)

	@classmethod
	def write_fields(cls, stream, instance):
		size = instance.get_pad(stream)
		if len(instance.data) != size:
			instance.data = cls._PAD * size
		stream.write(instance.data)

