from unittest.mock import Mock

import pytest

from e7epd import E7EPD, spec
from e7epd.test import MockDB
from e7epd_cli import cli


@pytest.mark.parametrize("first, accept_first, expected", [
    ("ABC", True, 5), ("abc", True, 5), ("ABC", False, 3),
])
def test_repeat_part_in_one_order(tmp_path, monkeypatch, first, accept_first, expected):
    order = tmp_path / "order.csv"
    order.write_text("Manufacturer Part Number,Description,Manufacturer,Quantity\n"
                     f"{first},Chip,Example,2\nABC,Chip,Example,3\n")
    app = Mock(db=E7EPD(MockDB()))
    app.choose_component_type.return_value = spec.IC
    app.ask_for_spec_input.return_value = "example"
    monkeypatch.setattr(cli.e7epd.label_making, "available", "offline")
    monkeypatch.setattr(cli.e7epd.label_making, "direct_printing_failed", False)
    monkeypatch.setattr(cli.questionary, "path", Mock(return_value=Mock(ask=lambda: str(order))))
    prompt = Mock()
    prompt.ask.return_value = True
    prompt.unsafe_ask.side_effect = [accept_first, True]
    monkeypatch.setattr(cli.questionary, "confirm", Mock(return_value=prompt))

    cli.import_order_csv(app)

    app.choose_component_type.assert_called_once()
    assert app.db.get_all_parts_by_keys(None, 'ipn').count('ABC') == 1
    assert app.db.get_part_by_ipn('ABC')['stock'] == expected
