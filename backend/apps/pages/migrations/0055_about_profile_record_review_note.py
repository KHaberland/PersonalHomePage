# flake8: noqa: E501
from django.db import migrations

DESCRIPTION_EN = (
    "The profile data has been checked against current experience and qualifications."
)
DESCRIPTION_RU = "Данные профиля сверены с текущим опытом и квалификациями."
DESCRIPTION_LV = (
    "Profila dati ir pārbaudīti atbilstoši pašreizējai pieredzei un kvalifikācijām."
)

PREVIOUS_EN = (
    "This profile is periodically updated based on professional experience, "
    "engineering projects and new qualifications."
)
PREVIOUS_RU = (
    "Этот профиль периодически обновляется на основе профессионального опыта, "
    "инженерных проектов и новых квалификаций."
)
PREVIOUS_LV = (
    "Šis profils periodiski tiek atjaunināts, balstoties uz profesionālo pieredzi, "
    "inženiertehniskajiem projektiem un jaunām kvalifikācijām."
)


def update_profile_record_description(apps, schema_editor):
    SiteTextBlock = apps.get_model("pages", "SiteTextBlock")
    SiteTextBlock.objects.filter(
        page="about",
        block="profile_record",
        key="description",
    ).update(
        text_en=DESCRIPTION_EN,
        text_ru=DESCRIPTION_RU,
        text_lv=DESCRIPTION_LV,
    )


def restore_profile_record_description(apps, schema_editor):
    SiteTextBlock = apps.get_model("pages", "SiteTextBlock")
    SiteTextBlock.objects.filter(
        page="about",
        block="profile_record",
        key="description",
    ).update(
        text_en=PREVIOUS_EN,
        text_ru=PREVIOUS_RU,
        text_lv=PREVIOUS_LV,
    )


class Migration(migrations.Migration):
    dependencies = [
        ("pages", "0054_shielding_gas_wizard_step_hints"),
    ]

    operations = [
        migrations.RunPython(
            update_profile_record_description,
            restore_profile_record_description,
        ),
    ]
