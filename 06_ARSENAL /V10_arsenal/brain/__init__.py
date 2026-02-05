"""
Brain module - AI reasoning engines
"""

from .geometry_engine import GeometryContextEngine
from .algebra_engine import AlgebraicContextEngine
from .combinatorics_engine import CombinatoricsContextEngine
from .universal_engine import UniversalContextEngine

__all__ = [
    'GeometryContextEngine',
    'AlgebraicContextEngine', 
    'CombinatoricsContextEngine',
    'UniversalContextEngine'
]
