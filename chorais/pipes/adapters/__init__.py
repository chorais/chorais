from chorais.pipes.adapters.aggregate import AggregatePipeAdapter
from chorais.pipes.adapters.emit import EmitPipeAdapter
from chorais.pipes.adapters.extract import ExtractPipeAdapter
from chorais.pipes.adapters.route import RoutePipeAdapter
from chorais.pipes.adapters.sanitize import SanitizePipeAdapter
from chorais.pipes.adapters.transform import TransformPipeAdapter


PIPES_PACK_V1_ADAPTERS = {
    "sanitize": SanitizePipeAdapter,
    "extract": ExtractPipeAdapter,
    "transform": TransformPipeAdapter,
    "route": RoutePipeAdapter,
    "aggregate": AggregatePipeAdapter,
    "emit": EmitPipeAdapter,
}


__all__ = [
    "AggregatePipeAdapter",
    "EmitPipeAdapter",
    "ExtractPipeAdapter",
    "PIPES_PACK_V1_ADAPTERS",
    "RoutePipeAdapter",
    "SanitizePipeAdapter",
    "TransformPipeAdapter",
]
