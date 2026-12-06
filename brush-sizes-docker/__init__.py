from krita import Krita, DockWidgetFactory, DockWidgetFactoryBase  # type: ignore
from .docker import BrushSizesMatrixDocker

DOCKER_ID = "brush_sizes_matrix"

# Krita 6 (PyQt6) scopes enums; Krita 5 (PyQt5) exposes them directly
try:
    DOCK_RIGHT = DockWidgetFactoryBase.DockPosition.DockRight
except AttributeError:
    DOCK_RIGHT = DockWidgetFactoryBase.DockRight

Krita.instance().addDockWidgetFactory(
    DockWidgetFactory(DOCKER_ID, DOCK_RIGHT, BrushSizesMatrixDocker)
)rom krita import Krita, DockWidgetFactory, DockWidgetFactoryBase  # type: ignore
from .docker import BrushSizesMatrixDocker

DOCKER_ID = "brush_sizes_matrix"

# Krita 6 (PyQt6) scopes enums; Krita 5 (PyQt5) exposes them directly
try:
    DOCK_RIGHT = DockWidgetFactoryBase.DockPosition.DockRight
except AttributeError:
    DOCK_RIGHT = DockWidgetFactoryBase.DockRight

Krita.instance().addDockWidgetFactory(
    DockWidgetFactory(DOCKER_ID, DOCK_RIGHT, BrushSizesMatrixDocker)
)
