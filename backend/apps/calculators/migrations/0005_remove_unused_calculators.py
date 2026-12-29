# flake8: noqa: E501
from django.db import migrations

REMOVED_SLUGS = (
    "heat-input",
    "gas-cutting",
    "welding-cost",
    "welding-parameters",
)

REMOVED_CALCULATORS = (
    {
        "name": "Heat Input Calculator",
        "description": "Calculate heat input: Q = (U × I × 60) / (1000 × v) [kJ/mm]",
        "slug": "heat-input",
    },
    {
        "name": "Gas Cutting Calculator",
        "description": "Gas cutting parameters by plate thickness",
        "slug": "gas-cutting",
    },
    {
        "name": "Welding Cost Calculator",
        "description": "Calculate welding cost: wire, gas, total",
        "slug": "welding-cost",
    },
    {
        "name": "Welding Parameters Calculator",
        "description": "Recommended welding parameters by thickness",
        "slug": "welding-parameters",
    },
)

TOOLS_SEO = {
    "en": (
        "Calculation layer for welding parameters: heat input, gas flow, shielding gas, cutting, cost, and welding settings.",
        "Calculation layer for welding parameters: shielding gas selection and gas flow.",
    ),
    "ru": (
        "Расчётный слой для сварочных параметров: тепловложение, расход газа, защитный газ, резка, стоимость и режимы.",
        "Расчётный слой для сварочных параметров: подбор защитного газа и расход газа.",
    ),
    "lv": (
        "Aprēķinu slānis metināšanas parametriem: siltuma ievade, gāzes plūsma, aizsarggāze, griešana, izmaksas un režīmi.",
        "Aprēķinu slānis metināšanas parametriem: aizsarggāzes izvēle un gāzes plūsma.",
    ),
}


def remove_calculators(apps, schema_editor):
    Calculator = apps.get_model("calculators", "Calculator")
    Calculator.objects.filter(slug__in=REMOVED_SLUGS).delete()

    SEOMetadata = apps.get_model("pages", "SEOMetadata")
    for language, (_old, new) in TOOLS_SEO.items():
        SEOMetadata.objects.filter(page="tools", language=language).update(
            description=new
        )


def restore_calculators(apps, schema_editor):
    Calculator = apps.get_model("calculators", "Calculator")
    for calc in REMOVED_CALCULATORS:
        Calculator.objects.get_or_create(slug=calc["slug"], defaults=calc)

    SEOMetadata = apps.get_model("pages", "SEOMetadata")
    for language, (old, _new) in TOOLS_SEO.items():
        SEOMetadata.objects.filter(page="tools", language=language).update(
            description=old
        )


class Migration(migrations.Migration):

    dependencies = [
        ("calculators", "0004_shielding_gas_calculator_metadata"),
        ("pages", "0033_common_ui_site_text_blocks"),
    ]

    operations = [
        migrations.RunPython(remove_calculators, restore_calculators),
    ]
