# flake8: noqa: E501
from django.db import migrations

BIO_LV_REPLACEMENTS = (
    ("salikšanai-metināšanai", "salikšanai un metināšanai"),
    ("gāzu aizsārggāzu maisījumu", "aizsarggāzu maisījumu"),
    ("2022. gadā gadā", "2022. gadā"),
)

BACHELOR_RU_NEW = "<p>Степень бакалавра</p>"
BACHELOR_RU_OLD = "<p>Степень бакалавра.</p>"

TOOLS_DESCRIPTION_NEW = {
    "text_en": "<p>Calculators for welding parameters: enter the starting values, get the result with units, and quickly check the settings.</p>",
    "text_ru": "<p>Калькуляторы сварочных параметров: введите исходные данные, получите результат с единицами измерения и быстро проверьте настройки.</p>",
    "text_lv": "<p>Metināšanas parametru kalkulatori: ievadiet sākotnējos datus, iegūstiet rezultātu ar mērvienībām un ātri pārbaudiet iestatījumus.</p>",
}

TOOLS_DESCRIPTION_OLD = {
    "text_en": "<p>Deterministic calculators for inputs, outputs, units, limits, and quick parameter validation.</p>",
    "text_ru": '<figure class="image"><img style="aspect-ratio:1983/793;" src="/media/Weld%20Zones%20and%20Peak%20Temperature%20Curve.png" width="1983" height="793"></figure><p>Детерминированные калькуляторы для вводных данных, результатов, единиц, ограничений и быстрой проверки параметров.</p>',
    "text_lv": "<p>Deterministiski kalkulatori ievadei, izvadei, vienībām, ierobežojumiem un ātrai parametru pārbaudei.</p>",
}

GAS_FLOW_HINT_LV_NEW = (
    "Aizsarggāzes plūsma pie degļa (L/min), pēc plūsmas mērītāja vai reduktora."
)
GAS_FLOW_HINT_LV_OLD = (
    "Aizsarggāzes plūsma pie lodes (L/min), pēc plūsmas mērītāja vai reduktora."
)


def _replace_all(text, pairs):
    result = text or ""
    for old, new in pairs:
        result = result.replace(old, new)
    return result


def apply_grammar_fixes(apps, schema_editor):
    About = apps.get_model("pages", "About")
    SiteTextBlock = apps.get_model("pages", "SiteTextBlock")

    about = About.objects.first()
    if about and about.bio_lv:
        about.bio_lv = _replace_all(about.bio_lv, BIO_LV_REPLACEMENTS)
        about.save(update_fields=["bio_lv"])

    SiteTextBlock.objects.filter(
        page="about",
        block="ui",
        key="bachelor",
        text_ru=BACHELOR_RU_OLD,
    ).update(text_ru=BACHELOR_RU_NEW)

    SiteTextBlock.objects.filter(
        page="tools",
        block="list_intro",
        key="toolsDescription",
    ).update(**TOOLS_DESCRIPTION_NEW)

    SiteTextBlock.objects.filter(
        page="calculators",
        block="gas-flow_fields",
        key="flowRate_hint",
    ).update(text_lv=GAS_FLOW_HINT_LV_NEW)


def revert_grammar_fixes(apps, schema_editor):
    About = apps.get_model("pages", "About")
    SiteTextBlock = apps.get_model("pages", "SiteTextBlock")

    about = About.objects.first()
    if about and about.bio_lv:
        about.bio_lv = _replace_all(
            about.bio_lv,
            tuple((new, old) for old, new in BIO_LV_REPLACEMENTS),
        )
        about.save(update_fields=["bio_lv"])

    SiteTextBlock.objects.filter(
        page="about",
        block="ui",
        key="bachelor",
        text_ru=BACHELOR_RU_NEW,
    ).update(text_ru=BACHELOR_RU_OLD)

    SiteTextBlock.objects.filter(
        page="tools",
        block="list_intro",
        key="toolsDescription",
    ).update(**TOOLS_DESCRIPTION_OLD)

    SiteTextBlock.objects.filter(
        page="calculators",
        block="gas-flow_fields",
        key="flowRate_hint",
    ).update(text_lv=GAS_FLOW_HINT_LV_OLD)


class Migration(migrations.Migration):
    dependencies = [
        ("pages", "0055_about_profile_record_review_note"),
    ]

    operations = [
        migrations.RunPython(apply_grammar_fixes, revert_grammar_fixes),
    ]
