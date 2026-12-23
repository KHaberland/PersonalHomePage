from django.db import migrations

OLD_HREF = "/tools/heat-input"
NEW_HREF = "/tools"


def _replace_href(apps, old, new):
    SiteTextBlock = apps.get_model("pages", "SiteTextBlock")
    for field in ("text_en", "text_ru", "text_lv"):
        SiteTextBlock.objects.filter(
            page="experience",
            key="case2MoreHref",
            **{field: old},
        ).update(**{field: new})


def retarget_heat_input_link(apps, schema_editor):
    _replace_href(apps, OLD_HREF, NEW_HREF)


def restore_heat_input_link(apps, schema_editor):
    _replace_href(apps, NEW_HREF, OLD_HREF)


class Migration(migrations.Migration):
    dependencies = [
        ("pages", "0056_grammar_about_tools_calculator"),
    ]

    operations = [
        migrations.RunPython(retarget_heat_input_link, restore_heat_input_link),
    ]
