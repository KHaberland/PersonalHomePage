# flake8: noqa: E501
from django.db import migrations


NEW = {
    "text_en": "Select the base metal composition: Fe steel — carbon steel; Cr-Ni steel — corrosion-resistant (austenitic stainless) steel; Al alloy — aluminium and aluminium alloys.",
    "text_ru": "Выберите состав основного материала: сталь Fe — углеродистая сталь; сталь Cr-Ni — коррозионностойкая (аустенитная нержавеющая) сталь; алюминиевый сплав — алюминий и алюминиевые сплавы.",
    "text_lv": "Izvēlieties pamatmateriāla sastāvu: Fe tērauds — oglekļa tērauds; Cr-Ni tērauds — korozijizturīgs (austenīta nerūsējošais) tērauds; Al sakausējums — alumīnijs un alumīnija sakausējumi.",
}

OLD = {
    "text_en": "Select the base metal composition: Fe steel — carbon steel; Cr-Ni steel — corrosion-resistant (austenitic stainless) steel; Al alloy — aluminium and aluminium alloys.",
    "text_ru": "Выберите состав основного материала: Fe steel — углеродистая сталь; Cr-Ni steel — коррозионностойкая (аустенитная нержавеющая) сталь; Al alloy — алюминий и алюминиевые сплавы.",
    "text_lv": "Izvēlieties pamatmateriāla sastāvu: Fe steel — oglekļa tērauds; Cr-Ni steel — korozijizturīgs (austenīta nerūsējošais) tērauds; Al alloy — alumīnijs un alumīnija sakausējumi.",
}


def localize_hint(apps, schema_editor):
    SiteTextBlock = apps.get_model("pages", "SiteTextBlock")
    SiteTextBlock.objects.filter(
        page="calculators", block="shielding-gas_wizard", key="stepMaterialHint"
    ).update(**NEW)


def restore_hint(apps, schema_editor):
    SiteTextBlock = apps.get_model("pages", "SiteTextBlock")
    SiteTextBlock.objects.filter(
        page="calculators", block="shielding-gas_wizard", key="stepMaterialHint"
    ).update(**OLD)


class Migration(migrations.Migration):
    dependencies = [
        ("pages", "0060_short_cookie_banner"),
    ]

    operations = [
        migrations.RunPython(localize_hint, restore_hint),
    ]
