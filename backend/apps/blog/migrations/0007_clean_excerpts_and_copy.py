# flake8: noqa: E501
import html
import re

from django.db import migrations


TAG_RE = re.compile(r"</?[a-zA-Z][^>]*>")
SPACE_RE = re.compile(r"\s+")

EXCERPT_FIELDS = ("excerpt_en", "excerpt_ru", "excerpt_lv")

TYPO_REPLACEMENTS = (
    ("сcurrent", "current"),
    ("Galvenie faktori izvēloties", "Galvenie faktori, izvēloties"),
)


def html_to_plain_text(value):
    text = html.unescape(value or "")
    text = TAG_RE.sub(" ", text)
    text = text.replace("\xa0", " ")
    return SPACE_RE.sub(" ", text).strip()


def apply_copy_fixes(apps, schema_editor):
    Post = apps.get_model("blog", "Post")
    for post in Post.objects.all():
        changed = False
        for field in EXCERPT_FIELDS:
            original = getattr(post, field) or ""
            cleaned = html_to_plain_text(original)
            for old, new in TYPO_REPLACEMENTS:
                cleaned = cleaned.replace(old, new)
            if cleaned != original:
                setattr(post, field, cleaned)
                changed = True
        if changed:
            post.save(update_fields=list(EXCERPT_FIELDS))


def noop_reverse(apps, schema_editor):
    return None


class Migration(migrations.Migration):

    dependencies = [
        ("blog", "0006_grammar_mag_article_and_mig_mag_tag"),
    ]

    operations = [
        migrations.RunPython(apply_copy_fixes, noop_reverse),
    ]
