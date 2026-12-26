from docs import best_parts, find_pages

INDEX = """
- [How to manage controllers](https://example.com/controllers.md): Bootstrap a controller, list controllers.
- [How to manage relations](https://example.com/relations.md): Integrate applications.
- [juju status](https://example.com/status.md): See also: show-model
"""


def test_finds_the_matching_page():
    pages = find_pages("ERROR No controllers registered", INDEX)
    assert pages == [("How to manage controllers", "https://example.com/controllers.md")]


def test_finds_nothing_for_nonsense():
    assert find_pages("my cat sat on the keyboard", INDEX) == []

def test_puts_the_best_section_first():
    page = "# Title\n## Remove a model\nDestroy it.\n## Register a controller\nBootstrap controllers."
    assert best_parts(page, "No controllers registered").startswith("## Register a controller")