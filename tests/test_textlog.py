from rich.text import Text

from textual.app import App, ComposeResult
from textual.widgets import RichLog


async def test_make_renderable_expand_tabs():
    # Regression test for https://github.com/Textualize/textual/issues/3007
    text_log = RichLog()
    renderable = text_log._make_renderable("\tfoo")
    assert isinstance(renderable, Text)
    assert renderable.plain == "        foo"


async def test_widest_line_width_shrinks_when_max_lines_trims() -> None:
    """When max_lines drops the widest line, the recorded width should shrink.

    Regression test for https://github.com/Textualize/textual/issues/6699
    """

    class RichLogMaxLinesApp(App[None]):
        def compose(self) -> ComposeResult:
            yield RichLog(max_lines=2)

    app = RichLogMaxLinesApp()
    async with app.run_test() as pilot:
        log = app.query_one(RichLog)
        log.write("A" * 100)
        await pilot.pause()
        assert log._widest_line_width == 100
        assert log.virtual_size.width == 100

        log.write("B" * 10)
        log.write("C" * 15)
        await pilot.pause()
        assert log._widest_line_width == 15
        assert log.virtual_size.width == 15

        log.write("D" * 40)
        await pilot.pause()
        assert log._widest_line_width == 40
        assert log.virtual_size.width == 40
