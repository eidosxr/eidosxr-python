"""The contextMenu event posted by the renderer parses into its model."""

import pytest
from pydantic import ValidationError

from eidosxr.spec.common import ContextMenuEvent

EVENT = {
    "action": "contextMenu",
    "source": "/root/children/#waves",
    "control": None,
    "pos": [412, 230],
    "coordinate": [174.8, -41.3],
    "object": {"type": "Feature", "properties": {"a": 1}},
    "data": {"id": "waves", "nodeType": "worldlayer"},
}


def test_parses_a_renderer_event():
    event = ContextMenuEvent(**EVENT)
    assert event.data.id == "waves"
    assert event.data.nodeType == "worldlayer"
    assert event.coordinate == [174.8, -41.3]


def test_rejects_another_action():
    with pytest.raises(ValidationError):
        ContextMenuEvent(**{**EVENT, "action": "click"})
