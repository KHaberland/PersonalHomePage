# flake8: noqa: E501
from django.db import migrations


GAS_FLOW_METADATA = {
    "name": "Gas Flow Calculator",
    "description": "Calculate gas consumption and cylinder duration",
    "name_en": "Gas Flow Calculator",
    "description_en": "Input flow and time; output gas volume and cylinder duration.",
    "name_ru": "Калькулятор расхода газа",
    "description_ru": "Ввод: расход и время; вывод: объём газа и ресурс баллона.",
    "name_lv": "Gāzes plūsmas kalkulators",
    "description_lv": "Ievade: plūsma un laiks; izvade: gāzes tilpums un balona ilgums.",
}

LEGACY_GAS_FLOW_METADATA = {
    "name": "Gas Flow Calculator",
    "description": "Calculate gas consumption and cylinder duration",
    "name_en": "Gas Flow Calculator",
    "description_en": "Calculate gas consumption and cylinder duration",
    "name_ru": "",
    "description_ru": "",
    "name_lv": "",
    "description_lv": "",
}


def update_gas_flow_metadata(apps, schema_editor):
    Calculator = apps.get_model("calculators", "Calculator")
    Calculator.objects.filter(slug="gas-flow").update(**GAS_FLOW_METADATA)


def restore_gas_flow_metadata(apps, schema_editor):
    Calculator = apps.get_model("calculators", "Calculator")
    Calculator.objects.filter(slug="gas-flow").update(**LEGACY_GAS_FLOW_METADATA)


class Migration(migrations.Migration):

    dependencies = [
        ("calculators", "0005_remove_unused_calculators"),
    ]

    operations = [
        migrations.RunPython(
            update_gas_flow_metadata,
            restore_gas_flow_metadata,
        ),
    ]
