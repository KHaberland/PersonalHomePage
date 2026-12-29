# flake8: noqa: E501
from django.db import migrations

POST_SLUG = "heat-input-calculation-welding"
TAG_SLUG = "mig-mag"
TAG_NAME = "MIG/MAG"

CONTENT_REPLACEMENTS = (
    ("подпора газа", "подбора газа"),
    (
        'Как вести горелку используя прием сварки "елочка".',
        "Как вести горелку, используя приём сварки «ёлочка»",
    ),
    ("Этот прием помогает", "Этот приём помогает"),
    (
        "коротких угловых (тавровых0 швов для сварки бытовых изделий, типа секции забора, навес, мангал.",
        "коротких угловых (тавровых) швов при сварке бытовых изделий, например секции забора, навеса или мангала.",
    ),
)

TITLE_RU_NEW = "МАГ сварка: приёмы для начинающих"
TITLE_RU_OLD = "МАГ сварка: приемы для начинающих"

TAG_NAMES_OLD = {
    "en": "Mig Mag",
    "ru": "Миг Маг",
    "lv": "Mig Mag",
}


def _replace_all(text, pairs):
    result = text or ""
    for old, new in pairs:
        result = result.replace(old, new)
    return result


def apply_grammar_fixes(apps, schema_editor):
    Post = apps.get_model("blog", "Post")
    Tag = apps.get_model("blog", "Tag")
    TagTranslation = apps.get_model("blog", "TagTranslation")

    post = Post.objects.filter(slug=POST_SLUG).first()
    if post:
        post.title_ru = TITLE_RU_NEW if post.title_ru == TITLE_RU_OLD else post.title_ru
        post.excerpt_ru = _replace_all(post.excerpt_ru, CONTENT_REPLACEMENTS)
        post.content_ru = _replace_all(post.content_ru, CONTENT_REPLACEMENTS)
        post.save(update_fields=["title_ru", "excerpt_ru", "content_ru"])

    tag = Tag.objects.filter(slug=TAG_SLUG).first()
    if tag:
        tag.name = TAG_NAME
        tag.save(update_fields=["name"])
        for language in ("en", "ru", "lv"):
            TagTranslation.objects.update_or_create(
                tag=tag,
                language=language,
                defaults={"name": TAG_NAME},
            )


def revert_grammar_fixes(apps, schema_editor):
    Post = apps.get_model("blog", "Post")
    Tag = apps.get_model("blog", "Tag")
    TagTranslation = apps.get_model("blog", "TagTranslation")

    reverse_pairs = tuple((new, old) for old, new in CONTENT_REPLACEMENTS)
    post = Post.objects.filter(slug=POST_SLUG).first()
    if post:
        post.title_ru = TITLE_RU_OLD if post.title_ru == TITLE_RU_NEW else post.title_ru
        post.excerpt_ru = _replace_all(post.excerpt_ru, reverse_pairs)
        post.content_ru = _replace_all(post.content_ru, reverse_pairs)
        post.save(update_fields=["title_ru", "excerpt_ru", "content_ru"])

    tag = Tag.objects.filter(slug=TAG_SLUG).first()
    if tag:
        tag.name = TAG_NAMES_OLD["en"]
        tag.save(update_fields=["name"])
        for language, name in TAG_NAMES_OLD.items():
            TagTranslation.objects.update_or_create(
                tag=tag,
                language=language,
                defaults={"name": name},
            )


class Migration(migrations.Migration):
    dependencies = [
        ("blog", "0005_multilingual_entities"),
    ]

    operations = [
        migrations.RunPython(apply_grammar_fixes, revert_grammar_fixes),
    ]
