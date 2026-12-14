from core.conditions import _be_not
from core.entities.element import Element
from core.typing_callable import Condition

not_ = _be_not

visible: Condition[Element] = Condition.raise_if_not(
    "is visible", predicate=lambda element: element().is_displayed()
)

disabled: Condition[Element] = Condition.raise_if_not(
    "is disabled", predicate=lambda element: not element().is_enabled()
)
