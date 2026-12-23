# flake8: noqa: E501
from django.db import migrations


HINT_BLOCKS = [
    (
        "stepMaterialHint",
        "Select the base metal composition: Fe steel — carbon steel; Cr-Ni steel — corrosion-resistant (austenitic stainless) steel; Al alloy — aluminium and aluminium alloys.",
        "Выберите состав основного материала: Fe steel — углеродистая сталь; Cr-Ni steel — коррозионностойкая (аустенитная нержавеющая) сталь; Al alloy — алюминий и алюминиевые сплавы.",
        "Izvēlieties pamatmateriāla sastāvu: Fe steel — oglekļa tērauds; Cr-Ni steel — korozijizturīgs (austenīta nerūsējošais) tērauds; Al alloy — alumīnijs un alumīnija sakausējumi.",
    ),
    (
        "stepProcessHint",
        "Select the welding process: MAG — welding with mechanical wire feed in active shielding gases; MIG — welding with mechanical wire feed in inert shielding gases; TIG — welding with a non-consumable tungsten electrode in inert shielding gases.",
        "Выберите сварочный процесс: MAG — сварка с механической подачей проволоки в среде активных газов; MIG — сварка с механической подачей проволоки в среде инертных газов; TIG — сварка неплавящимся вольфрамовым электродом в среде инертных газов.",
        "Izvēlieties metināšanas procesu: MAG — metināšana ar mehānisku stieples padevi aktīvo gāzu vidē; MIG — metināšana ar mehānisku stieples padevi inertu gāzu vidē; TIG — metināšana ar neizkūstošu volframa elektrodu inertu gāzu vidē.",
    ),
    (
        "stepThicknessHint",
        "Select the thickness of the material to be welded: < 10 (5) mm — less than 10(5) mm; > 10 (5) mm - more than 10 (5) mm",
        "Выберите толщину свариваемого материала: < 10 (5) mm — менее 10(5) mm; > 10 (5) mm - более 10 (5) mm",
        "Izvēlieties metināmā materiāla biezumu: < 10 (5) mm — mazāk par 10(5) mm; > 10 (5) mm - vairāk par 10 (5) mm",
    ),
    (
        "stepGasHint",
        "Select a suitable shielding gas.",
        "Выберите подходящий защитный газ.",
        "Izvēlieties piemērotu aizsarggāzi.",
    ),
]


def upsert_blocks(apps, page, block, rows):
    SiteTextBlock = apps.get_model("pages", "SiteTextBlock")
    for key, text_en, text_ru, text_lv in rows:
        SiteTextBlock.objects.update_or_create(
            page=page,
            block=block,
            key=key,
            defaults={
                "text_en": text_en,
                "text_ru": text_ru,
                "text_lv": text_lv,
            },
        )


def seed_step_hints(apps, schema_editor):
    upsert_blocks(apps, "calculators", "shielding-gas_wizard", HINT_BLOCKS)


def remove_step_hints(apps, schema_editor):
    SiteTextBlock = apps.get_model("pages", "SiteTextBlock")
    SiteTextBlock.objects.filter(
        page="calculators",
        block="shielding-gas_wizard",
        key__in=[key for key, *_ in HINT_BLOCKS],
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("pages", "0053_solutions_hero_nav_validation_copy"),
    ]

    operations = [
        migrations.RunPython(seed_step_hints, remove_step_hints),
    ]
