"""Генерация pytest-тестов на основе YAML-спецификации."""

import builtins
from pathlib import Path
import re

import yaml


def load_config(config_path: Path) -> dict:
    """Загружает настройки генератора."""
    with config_path.open("r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def load_specification(spec_path: Path) -> dict:
    """Загружает YAML-спецификацию модуля."""
    with spec_path.open("r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def make_test_name(method_name: str, class_name: str, index: int) -> str:
    """Формирует имя тестовой функции."""
    name = "{}_{}_{}".format(method_name, class_name, index)
    return re.sub(r"\W|^(?=\d)", "_", name)


def generate_tests(specification: dict) -> str:
    """Создаёт код pytest-тестов по классам эквивалентности."""
    lines = [
        '"""Автоматически сгенерированные тесты TemperatureConverter."""',
        "",
        "import builtins",
        "import pytest",
        "",
        "from implementations.temperature_converter import TemperatureConverter",
        "",
    ]

    for method in specification["methods"]:
        method_name = method["name"]

        for equivalence_class in method["equivalence_classes"]:
            class_name = equivalence_class["name"]

            for index, case in enumerate(equivalence_class["cases"], start=1):
                test_name = make_test_name(method_name, class_name, index)
                input_value = repr(case["input"])

                lines.extend([
                    "",
                    "def test_{}():".format(test_name),
                    '    """Проверка метода {}."""'.format(method_name),
                    "    converter = TemperatureConverter()",
                ])

                if "expected_exception" in case:
                    exceptions = case["expected_exception"]
                    exception_names = ", ".join(
                        "builtins.{}".format(name) for name in exceptions
                    )
                    lines.extend([
                        "    with pytest.raises(({})):".format(exception_names),
                        "        converter.{}({})".format(
                            method_name, input_value
                        ),
                    ])
                else:
                    expected = repr(case["expected"])
                    lines.extend([
                        "    result = converter.{}({})".format(
                            method_name, input_value
                        ),
                        "    assert result == pytest.approx({}, abs=1e-9)".format(
                            expected
                        ),
                    ])

    return "\n".join(lines) + "\n"


def main() -> None:
    """Загружает настройки и создаёт файл с тестами."""
    project_root = Path(__file__).resolve().parent.parent

    config = load_config(project_root / "config.yaml")

    spec_path = project_root / config["specification"]["path"]
    specification = load_specification(spec_path)

    tests_code = generate_tests(specification)

    output_dir = project_root / config["generation"]["output_dir"]
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / config["generation"]["output_file"]
    output_file.write_text(tests_code, encoding="utf-8")

    print("Тесты успешно сгенерированы: {}".format(output_file))


if __name__ == "__main__":
    main()
