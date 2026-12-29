# flake8: noqa: E501
from django.db import migrations


RETENTION_EN_OLD = "<p><strong>Retention:</strong> contact and article questions are kept as long as needed to handle the request and maintain service history. You may request deletion by email.</p>"
RETENTION_RU_OLD = "<p><strong>Срок хранения:</strong> обращения и вопросы хранятся столько, сколько нужно для ответа и истории сервиса. Можно запросить удаление по email.</p>"
RETENTION_LV_OLD = "<p><strong>Glabāšana:</strong> jautājumi tiek glabāti tik ilgi, cik nepieciešams atbildei un pakalpojuma vēsturei. Varat pieprasīt dzēšanu pa e-pastu.</p>"

RETENTION_EN_NEW = (
    "<p><strong>Retention:</strong> contact inquiries and article questions are kept for 24 months from submission. "
    "Unconfirmed newsletter subscriptions are deleted after 30 days. Active confirmed subscriptions are kept while you remain subscribed. "
    "After unsubscribe, the local record is kept for 36 months as proof of consent and then deleted. "
    "The form and newsletter event log is kept for 24 months. After hosting is in place, backup copies will be kept for no more than 30 days. "
    "You may request earlier deletion via the contact page.</p>"
)
RETENTION_RU_NEW = (
    "<p><strong>Срок хранения:</strong> обращения с контактной формы и вопросы к статьям хранятся 24 месяца с момента отправки. "
    "Неподтверждённые подписки на рассылку удаляются через 30 дней. Подтверждённые активные подписки хранятся, пока вы остаётесь в списке. "
    "После отписки локальная запись хранится 36 месяцев как доказательство согласия и затем удаляется. "
    "Журнал событий форм и рассылки хранится 24 месяца. После размещения сайта на хостинге резервные копии будут храниться не более 30 дней. "
    "Можно запросить удаление раньше через страницу контактов.</p>"
)
RETENTION_LV_NEW = (
    "<p><strong>Glabāšana:</strong> kontaktu formas pieprasījumi un jautājumi pie rakstiem tiek glabāti 24 mēnešus no iesniegšanas. "
    "Neapstiprināti jaunumu abonementi tiek dzēsti pēc 30 dienām. Apstiprināti aktīvi abonementi tiek glabāti, kamēr paliekat sarakstā. "
    "Pēc atrakstīšanās lokālais ieraksts tiek glabāts 36 mēnešus kā piekrišanas pierādījums un pēc tam dzēsts. "
    "Formu un jaunumu notikumu žurnāls tiek glabāts 24 mēnešus. Pēc vietnes izvietošanas hostinga rezerves kopijas tiks glabātas ne ilgāk kā 30 dienas. "
    "Varat pieprasīt dzēšanu agrāk, izmantojot kontaktu lapu.</p>"
)

FORM_HINT_EN = "Oleg Suvorov is the data controller. We process your email, optional name, request type and message to reply to this inquiry."
FORM_HINT_RU = "Контролёр данных — Oleg Suvorov. Мы обрабатываем email, необязательное имя, тип запроса и текст сообщения, чтобы ответить на обращение."
FORM_HINT_LV = "Datu pārzinis ir Oleg Suvorov. Mēs apstrādājam e-pastu, neobligāto vārdu, pieprasījuma veidu un ziņas tekstu, lai atbildētu uz šo jautājumu."

FORM_HINT_EN_OLD = "We will receive your message and respond by email."
FORM_HINT_RU_OLD = "Мы получим ваше сообщение и ответим по email."
FORM_HINT_LV_OLD = "Mēs saņemsim jūsu ziņu un atbildēsim pa e-pastu."

CONSENT_LABELS = (
    "I agree to receive emails about new articles.",
    "Я соглашаюсь получать письма о новых статьях.",
    "Es piekrītu saņemt e-pastus par jauniem rakstiem.",
)


def _replace_retention(apps, old_en, old_ru, old_lv, new_en, new_ru, new_lv):
    SiteTextBlock = apps.get_model("pages", "SiteTextBlock")
    block = SiteTextBlock.objects.filter(
        page="legal", block="privacy", key="body"
    ).first()
    if not block:
        return
    updates = {}
    if old_en in (block.text_en or ""):
        updates["text_en"] = block.text_en.replace(old_en, new_en)
    if old_ru in (block.text_ru or ""):
        updates["text_ru"] = block.text_ru.replace(old_ru, new_ru)
    if old_lv in (block.text_lv or ""):
        updates["text_lv"] = block.text_lv.replace(old_lv, new_lv)
    if updates:
        SiteTextBlock.objects.filter(pk=block.pk).update(**updates)


def apply_pre_publication_texts(apps, schema_editor):
    SiteTextBlock = apps.get_model("pages", "SiteTextBlock")
    _replace_retention(
        apps,
        RETENTION_EN_OLD,
        RETENTION_RU_OLD,
        RETENTION_LV_OLD,
        RETENTION_EN_NEW,
        RETENTION_RU_NEW,
        RETENTION_LV_NEW,
    )
    SiteTextBlock.objects.update_or_create(
        page="contact",
        block="form",
        key="formHint",
        defaults={
            "text_en": FORM_HINT_EN,
            "text_ru": FORM_HINT_RU,
            "text_lv": FORM_HINT_LV,
        },
    )
    SiteTextBlock.objects.update_or_create(
        page="contact",
        block="form",
        key="formName",
        defaults={
            "text_en": "Name (optional)",
            "text_ru": "Имя (необязательно)",
            "text_lv": "Vārds (neobligāti)",
        },
    )
    SiteTextBlock.objects.update_or_create(
        page="blog",
        block="article_question",
        key="nameLabel",
        defaults={
            "text_en": "Name (optional)",
            "text_ru": "Имя (необязательно)",
            "text_lv": "Vārds (neobligāti)",
        },
    )
    SiteTextBlock.objects.update_or_create(
        page="blog",
        block="newsletter",
        key="consentLabel",
        defaults={
            "text_en": CONSENT_LABELS[0],
            "text_ru": CONSENT_LABELS[1],
            "text_lv": CONSENT_LABELS[2],
        },
    )


def revert_pre_publication_texts(apps, schema_editor):
    SiteTextBlock = apps.get_model("pages", "SiteTextBlock")
    _replace_retention(
        apps,
        RETENTION_EN_NEW,
        RETENTION_RU_NEW,
        RETENTION_LV_NEW,
        RETENTION_EN_OLD,
        RETENTION_RU_OLD,
        RETENTION_LV_OLD,
    )
    SiteTextBlock.objects.filter(page="contact", block="form", key="formHint").update(
        text_en=FORM_HINT_EN_OLD,
        text_ru=FORM_HINT_RU_OLD,
        text_lv=FORM_HINT_LV_OLD,
    )
    SiteTextBlock.objects.filter(page="contact", block="form", key="formName").update(
        text_en="Name", text_ru="Имя", text_lv="Vārds"
    )
    SiteTextBlock.objects.filter(
        page="blog", block="article_question", key="nameLabel"
    ).update(text_en="Name", text_ru="Имя", text_lv="Vārds")
    SiteTextBlock.objects.filter(
        page="blog", block="newsletter", key="consentLabel"
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("pages", "0057_experience_heat_input_link"),
    ]

    operations = [
        migrations.RunPython(apply_pre_publication_texts, revert_pre_publication_texts),
    ]
