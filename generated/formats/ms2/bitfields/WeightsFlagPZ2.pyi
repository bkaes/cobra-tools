from generated.bitfield import BasicBitfield
from generated.formats.ms2.enums.MeshFormat import MeshFormat


class WeightsFlagPZ2(BasicBitfield):
    mesh_format: MeshFormat
    material_effects: bool
    unk_pz_2: bool
    has_weights: bool
    bone_index: int
