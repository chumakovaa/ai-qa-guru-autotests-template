from typing import Union

from core.entities.element import Element
from core.typing_callable import Command


class js:
    click: Command[Element] = Command(
        "click by js", lambda element: element.execute_script("element.click()")
    )

    @staticmethod
    def click_with_offset(*, x_offset=0, y_offset=0) -> Command[Element]:
        def fn(element: Element) -> None:
            element.execute_script(
                """
                const offsetX = arguments[0]
                const offsetY = arguments[1]
                const rect = element.getBoundingClientRect()

                fn mouseEvent() {
                  if (typeof (Event) === 'fn') {
                    return new MouseEvent('click', {
                      view: window,
                      bubbles: true,
                      cancelable: true,
                      clientX: rect.left + rect.width / 2 + offsetX,
                      clientY: rect.top + rect.height / 2 + offsetY
                    })
                  }
                  else {
                    const event = document.createEvent('MouseEvent')
                    event.initEvent('click', true, true)
                    event.type = 'click'
                    event.view = window
                    event.clientX = rect.left + rect.width / 2 + offsetX
                    event.clientY = rect.top + rect.height / 2 + offsetY
                    return event
                  }
                }
                element.dispatchEvent(mouseEvent())
                """,
                x_offset,
                y_offset,
            )

        return Command[Element](
            f"click with (xoffset={x_offset},yoffset={y_offset}) by js", fn
        )

    @staticmethod
    def set_value(value: Union[str, int]) -> Command[Element]:
        def fn(element: Element):
            element.execute_script(
                """
                var text = arguments[0];
                var maxlength = element.getAttribute('maxlength') === null
                    ? -1
                    : parseInt(element.getAttribute('maxlength'));
                element.value = maxlength === -1
                    ? text
                    : text.length <= maxlength
                        ? text
                        : text.substring(0, maxlength);
                return null;
                """,
                str(value),
            )

        return Command[Element](f"set value by js: {value}", fn)
