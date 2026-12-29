# flake8: noqa: E501
from django.db import migrations


BANNER = {
    "text_en": "Only necessary cookies are used. Analytics and marketing are currently off.",
    "text_ru": "Используются только необходимые cookies. Аналитика и маркетинг сейчас выключены.",
    "text_lv": "Tiek izmantotas tikai nepieciešamās sīkdatnes. Analītika un mārketings pašlaik ir izslēgti.",
}

PREVIOUS = {
    "text_en": "This site uses only necessary cookies and local storage for language and your consent choice. Analytics and marketing cookies are currently off. You can accept, reject optional cookies or manage preferences.",
    "text_ru": "Сайт использует только необходимые cookies и локальное хранилище для языка и записи вашего выбора. Аналитика и маркетинг сейчас выключены. Можно принять, отклонить необязательные cookies или открыть настройки.",
    "text_lv": "Vietne izmanto tikai nepieciešamās sīkdatnes un lokālo glabātuvi valodai un jūsu izvēles ierakstam. Analītika un mārketings pašlaik ir izslēgti. Varat pieņemt, noraidīt neobligātās sīkdatnes vai atvērt iestatījumus.",
}


def shorten_banner(apps, schema_editor):
    SiteTextBlock = apps.get_model("pages", "SiteTextBlock")
    SiteTextBlock.objects.filter(
        page="common", block="cookie_consent", key="bannerText"
    ).update(**BANNER)


def restore_banner(apps, schema_editor):
    SiteTextBlock = apps.get_model("pages", "SiteTextBlock")
    SiteTextBlock.objects.filter(
        page="common", block="cookie_consent", key="bannerText"
    ).update(**PREVIOUS)


class Migration(migrations.Migration):
    dependencies = [
        ("pages", "0059_audit_seo_cookies_not_found"),
    ]

    operations = [
        migrations.RunPython(shorten_banner, restore_banner),
    ]
