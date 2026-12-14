from core.entities.element import Element
from core.typing_callable import Condition

visible: Condition[Element] = Condition.raise_if(
    "is not visible", predicate=lambda element: element().is_displayed()
)

disabled: Condition[Element] = Condition.raise_if(
    "is not disabled", predicate=lambda element: not element().is_enabled()
)
