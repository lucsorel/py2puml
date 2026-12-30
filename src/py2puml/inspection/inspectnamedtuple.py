from importlib import import_module
from inspect import isclass
from typing import Dict, Type

from py2puml.domain.umlclass import UmlAttribute, UmlClass
from py2puml.domain.umlitem import UmlItem
from py2puml.parsing.astvisitors import shorten_compound_type_annotation
from py2puml.parsing.moduleresolver import ModuleResolver


def inspect_namedtuple_type(namedtuple_type: Type, namedtuple_type_fqn: str, domain_items_by_fqn: Dict[str, UmlItem]):
    annotations = namedtuple_type.__annotations__
    module_resolver = None
    attributes = []
    for field in namedtuple_type._fields:
        field_type = 'Any'
        if field in annotations:
            annotation = annotations[field]
            if isclass(annotation):
                field_type = annotation.__name__
            else:
                if module_resolver is None:
                    module_resolver = ModuleResolver(import_module(namedtuple_type.__module__))
                field_type, _ = shorten_compound_type_annotation(str(annotation), module_resolver)
        attributes.append(UmlAttribute(field, field_type, False))

    domain_items_by_fqn[namedtuple_type_fqn] = UmlClass(
        name=namedtuple_type.__name__, fqn=namedtuple_type_fqn, attributes=attributes
    )
