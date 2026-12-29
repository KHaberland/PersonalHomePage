# flake8: noqa: E501
from django.db import migrations, models


COOKIE_BANNER = {
    "bannerText": (
        "This site uses only necessary cookies and local storage for language and your consent choice. Analytics and marketing cookies are currently off. You can accept, reject optional cookies or manage preferences.",
        "Сайт использует только необходимые cookies и локальное хранилище для языка и записи вашего выбора. Аналитика и маркетинг сейчас выключены. Можно принять, отклонить необязательные cookies или открыть настройки.",
        "Vietne izmanto tikai nepieciešamās sīkdatnes un lokālo glabātuvi valodai un jūsu izvēles ierakstam. Analītika un mārketings pašlaik ir izslēgti. Varat pieņemt, noraidīt neobligātās sīkdatnes vai atvērt iestatījumus.",
    ),
    "analyticsDesc": (
        "Analytics is currently not enabled on this site. This category stays off unless a provider is added later.",
        "Аналитика на сайте сейчас не подключена. Эта категория остаётся выключенной, пока провайдер не будет добавлен позже.",
        "Analītika vietnē pašlaik nav ieslēgta. Šī kategorija paliek izslēgta, kamēr pakalpojums netiks pievienots vēlāk.",
    ),
}

COOKIE_POLICY_BODY = {
    "en": (
        "<p>This page describes how this website uses cookies and similar technologies.</p>"
        "<h2>What is used today</h2>"
        "<p>The site currently uses only necessary cookies and local storage. Analytics and marketing cookies are not enabled. The site does not analyse traffic and does not personalise content.</p>"
        "<h2>How consent works</h2>"
        "<p>The cookie banner records your choice for optional categories. Optional analytics and marketing tools stay off. You can change your choice at any time using the cookie settings control at the bottom of this page.</p>"
        "<h2>How to change your settings</h2>"
        "<p>You can manage cookie preferences in three ways:</p>"
        "<ol><li><strong>Cookie banner</strong> — on your first visit (or after consent expires), use Accept all, Reject all, or Manage preferences.</li>"
        "<li><strong>This page</strong> — click the Cookie settings link at the bottom of this page to reopen the preferences dialog.</li>"
        "<li><strong>Site footer</strong> — use the Cookie settings link in the footer on any page.</li></ol>"
        "<p>Necessary cookies remain always active. Optional categories stay unused while analytics and marketing are not enabled.</p>"
        "<h2>Consent storage and expiry</h2>"
        "<p>Your choices are saved in browser localStorage under the key <code>cookie_consent_v1</code> for <strong>12 months</strong> from the date of consent. After expiry, the cookie banner is shown again.</p>"
        "<h2>Categories</h2>"
        "<ul><li><strong>Necessary</strong> — site delivery, security, language, and storing your consent record.</li>"
        "<li><strong>Analytics</strong> — not enabled on this site.</li>"
        "<li><strong>Marketing</strong> — not in use.</li></ul>"
        "<h2>Cookie inventory</h2>"
        "<p>The table lists cookies and similar storage used today.</p>"
        "<table><thead><tr><th>Name</th><th>Category</th><th>Purpose</th><th>Duration</th><th>Status</th></tr></thead>"
        "<tbody><tr><td>Technical cookies (hosting / Next.js)</td><td>Necessary</td><td>Basic site delivery, security and routing</td><td>Session</td><td>Active</td></tr>"
        "<tr><td>cookie_consent_v1 (localStorage)</td><td>Necessary</td><td>Stores your cookie consent choices</td><td>12 months</td><td>Active</td></tr>"
        "<tr><td>Analytics cookies</td><td>Analytics</td><td>Usage statistics</td><td>—</td><td>Not enabled</td></tr>"
        "<tr><td>Marketing cookies</td><td>Marketing</td><td>Advertising or email tracking</td><td>—</td><td>Not in use</td></tr></tbody></table>"
    ),
    "ru": (
        "<p>На этой странице описано, как сайт использует cookies и похожие технологии.</p>"
        "<h2>Что используется сейчас</h2>"
        "<p>Сейчас сайт использует только необходимые cookies и локальное хранилище. Аналитические и маркетинговые cookies не подключены. Сайт не анализирует трафик и не персонализирует контент.</p>"
        "<h2>Как работает согласие</h2>"
        "<p>Баннер cookies сохраняет ваш выбор по необязательным категориям. Аналитика и маркетинг остаются выключенными. Изменить выбор можно в любой момент через настройки cookies внизу страницы.</p>"
        "<h2>Как изменить настройки</h2>"
        "<p>Управлять cookies можно тремя способами:</p>"
        "<ol><li><strong>Баннер cookies</strong> — при первом визите (или после истечения срока согласия): Принять все, Отклонить все или Настроить.</li>"
        "<li><strong>Эта страница</strong> — ссылка «Настройки cookies» внизу страницы открывает диалог предпочтений.</li>"
        "<li><strong>Footer сайта</strong> — ссылка «Настройки cookies» в подвале на любой странице.</li></ol>"
        "<p>Необходимые cookies всегда активны. Необязательные категории не используются, пока аналитика и маркетинг выключены.</p>"
        "<h2>Хранение согласия и срок</h2>"
        "<p>Выбор сохраняется в localStorage браузера под ключом <code>cookie_consent_v1</code> на <strong>12 месяцев</strong> с даты согласия. После истечения срока баннер показывается снова.</p>"
        "<h2>Категории</h2>"
        "<ul><li><strong>Необходимые</strong> — доставка сайта, безопасность, язык и запись вашего согласия.</li>"
        "<li><strong>Аналитические</strong> — на сайте не подключены.</li>"
        "<li><strong>Маркетинговые</strong> — не используются.</li></ul>"
        "<h2>Список cookies</h2>"
        "<p>В таблице — cookies и похожее хранилище, которое используется сейчас.</p>"
        "<table><thead><tr><th>Название</th><th>Категория</th><th>Назначение</th><th>Срок</th><th>Статус</th></tr></thead>"
        "<tbody><tr><td>Технические cookies (хостинг / Next.js)</td><td>Необходимые</td><td>Базовая доставка сайта, безопасность и маршрутизация</td><td>Сессия</td><td>Активны</td></tr>"
        "<tr><td>cookie_consent_v1 (localStorage)</td><td>Необходимые</td><td>Хранит ваш выбор по cookies</td><td>12 месяцев</td><td>Активно</td></tr>"
        "<tr><td>Аналитические cookies</td><td>Аналитические</td><td>Статистика использования</td><td>—</td><td>Не включены</td></tr>"
        "<tr><td>Маркетинговые cookies</td><td>Маркетинговые</td><td>Реклама или email-tracking</td><td>—</td><td>Не используются</td></tr></tbody></table>"
    ),
    "lv": (
        "<p>Šajā lapā aprakstīts, kā vietne izmanto sīkdatnes un līdzīgas tehnoloģijas.</p>"
        "<h2>Kas tiek izmantots šobrīd</h2>"
        "<p>Vietne pašlaik izmanto tikai nepieciešamās sīkdatnes un lokālo glabātuvi. Analītikas un mārketinga sīkdatnes nav ieslēgtas. Vietne neanalizē apmeklējumu un nepersonalizē saturu.</p>"
        "<h2>Kā darbojas piekrišana</h2>"
        "<p>Sīkdatņu baneris saglabā jūsu izvēli par neobligātajām kategorijām. Analītika un mārketings paliek izslēgti. Izvēli var mainīt jebkurā brīdī, izmantojot sīkdatņu iestatījumus lapas apakšā.</p>"
        "<h2>Kā mainīt iestatījumus</h2>"
        "<p>Sīkdatņu preferences var pārvaldīt trīs veidos:</p>"
        "<ol><li><strong>Sīkdatņu baneris</strong> — pirmajā apmeklējumā (vai pēc piekrišanas termiņa beigām): Pieņemt visas, Noraidīt visas vai Pārvaldīt preferences.</li>"
        "<li><strong>Šī lapa</strong> — saite «Sīkdatņu iestatījumi» lapas apakšā atver preferences dialogu.</li>"
        "<li><strong>Vietnes kājene</strong> — saite «Sīkdatņu iestatījumi» kājenē jebkurā lapā.</li></ol>"
        "<p>Nepieciešamās sīkdatnes vienmēr ir aktīvas. Neobligātās kategorijas netiek izmantotas, kamēr analītika un mārketings ir izslēgti.</p>"
        "<h2>Piekrišanas glabāšana un termiņš</h2>"
        "<p>Izvēle tiek saglabāta pārlūka localStorage ar atslēgu <code>cookie_consent_v1</code> uz <strong>12 mēnešiem</strong> no piekrišanas datuma. Pēc termiņa beigām baneris parādās atkal.</p>"
        "<h2>Kategorijas</h2>"
        "<ul><li><strong>Nepieciešamās</strong> — vietnes piegāde, drošība, valoda un jūsu piekrišanas ieraksts.</li>"
        "<li><strong>Analītikas</strong> — vietnē nav ieslēgtas.</li>"
        "<li><strong>Mārketinga</strong> — netiek izmantotas.</li></ul>"
        "<h2>Sīkdatņu saraksts</h2>"
        "<p>Tabulā ir sīkdatnes un līdzīga glabātuve, ko izmantojam šobrīd.</p>"
        "<table><thead><tr><th>Nosaukums</th><th>Kategorija</th><th>Mērķis</th><th>Ilgtspēja</th><th>Statuss</th></tr></thead>"
        "<tbody><tr><td>Tehniskās sīkdatnes (hostings / Next.js)</td><td>Nepieciešamās</td><td>Pamata piegāde, drošība un maršrutēšana</td><td>Sesija</td><td>Aktīvas</td></tr>"
        "<tr><td>cookie_consent_v1 (localStorage)</td><td>Nepieciešamās</td><td>Glabā jūsu sīkdatņu izvēli</td><td>12 mēneši</td><td>Aktīva</td></tr>"
        "<tr><td>Analītikas sīkdatnes</td><td>Analītikas</td><td>Apmeklējumu statistika</td><td>—</td><td>Nav ieslēgtas</td></tr>"
        "<tr><td>Mārketinga sīkdatnes</td><td>Mārketinga</td><td>Reklāma vai e-pasta izsekošana</td><td>—</td><td>Netiek izmantotas</td></tr></tbody></table>"
    ),
}

NOT_FOUND_BLOCKS = (
    (
        "title",
        "Page not found",
        "Страница не найдена",
        "Lapa nav atrasta",
    ),
    (
        "description",
        "The page you requested does not exist or has been moved.",
        "Запрошенная страница не существует или была перемещена.",
        "Pieprasītā lapa neeksistē vai ir pārvietota.",
    ),
    (
        "homeCta",
        "Back to home",
        "На главную",
        "Uz sākumlapu",
    ),
)

SEO_PAGES = {
    "privacy": {
        "en": (
            "Privacy Policy | Oleg Suvorov",
            "How we process personal data for contact forms and the blog newsletter, including Brevo as email provider.",
        ),
        "ru": (
            "Политика конфиденциальности | Олег Суворов",
            "Как мы обрабатываем персональные данные в формах и рассылке блога, включая Brevo как email-провайдера.",
        ),
        "lv": (
            "Privātuma politika | Olegs Suvorovs",
            "Kā mēs apstrādājam personas datus kontaktu formās un bloga jaunumu abonementā, tostarp Brevo kā e-pasta pakalpojumu.",
        ),
    },
    "cookiePolicy": {
        "en": (
            "Cookie Policy | Oleg Suvorov",
            "How this website uses cookies, what categories we use, and how to change your preferences.",
        ),
        "ru": (
            "Политика cookies | Олег Суворов",
            "Как сайт использует cookies, какие категории применяются и как изменить настройки.",
        ),
        "lv": (
            "Sīkdatņu politika | Olegs Suvorovs",
            "Kā vietne izmanto sīkdatnes, kādas kategorijas tiek lietotas un kā mainīt preferences.",
        ),
    },
    "terms": {
        "en": (
            "Terms of Use | Oleg Suvorov",
            "Terms of use for this website: informational content, liability limits, and intellectual property.",
        ),
        "ru": (
            "Условия использования | Олег Суворов",
            "Условия использования сайта: информационный характер материалов, ограничение ответственности и интеллектуальная собственность.",
        ),
        "lv": (
            "Lietošanas noteikumi | Olegs Suvorovs",
            "Vietnes lietošanas noteikumi: informatīvs saturs, atbildības ierobežojumi un intelektuālais īpašums.",
        ),
    },
}

HOME_LV_DESCRIPTION_NEW = "Sākumlapa starptautiskajam metināšanas inženierim: sekojiet ceļam loģika -> pierādījums -> zināšanas un pēc tam pārbaudiet parametrus ar rīkiem."
HOME_LV_DESCRIPTION_OLD = "International Welding Engineer sākumlapa: sekojiet ceļam loģika -> pierādījums -> zināšanas un pēc tam pārbaudiet parametrus ar rīkiem."


def apply_audit_texts(apps, schema_editor):
    SiteTextBlock = apps.get_model("pages", "SiteTextBlock")
    SEOMetadata = apps.get_model("pages", "SEOMetadata")

    for key, (text_en, text_ru, text_lv) in COOKIE_BANNER.items():
        SiteTextBlock.objects.filter(
            page="common", block="cookie_consent", key=key
        ).update(text_en=text_en, text_ru=text_ru, text_lv=text_lv)

    SiteTextBlock.objects.filter(
        page="legal", block="cookie_policy", key="body"
    ).update(
        text_en=COOKIE_POLICY_BODY["en"],
        text_ru=COOKIE_POLICY_BODY["ru"],
        text_lv=COOKIE_POLICY_BODY["lv"],
    )

    for key, text_en, text_ru, text_lv in NOT_FOUND_BLOCKS:
        SiteTextBlock.objects.update_or_create(
            page="common",
            block="not_found",
            key=key,
            defaults={
                "text_en": text_en,
                "text_ru": text_ru,
                "text_lv": text_lv,
            },
        )

    for page, languages in SEO_PAGES.items():
        for language, (title, description) in languages.items():
            SEOMetadata.objects.update_or_create(
                page=page,
                language=language,
                defaults={"title": title, "description": description},
            )

    SEOMetadata.objects.filter(page="home", language="lv").update(
        description=HOME_LV_DESCRIPTION_NEW
    )


def revert_audit_texts(apps, schema_editor):
    SiteTextBlock = apps.get_model("pages", "SiteTextBlock")
    SEOMetadata = apps.get_model("pages", "SEOMetadata")
    SiteTextBlock.objects.filter(page="common", block="not_found").delete()
    SEOMetadata.objects.filter(page__in=["privacy", "cookiePolicy", "terms"]).delete()
    SEOMetadata.objects.filter(page="home", language="lv").update(
        description=HOME_LV_DESCRIPTION_OLD
    )


class Migration(migrations.Migration):
    dependencies = [
        ("pages", "0058_pre_publication_privacy_forms"),
    ]

    operations = [
        migrations.AlterField(
            model_name="seometadata",
            name="page",
            field=models.CharField(
                choices=[
                    ("home", "Home"),
                    ("about", "About"),
                    ("experience", "Experience"),
                    ("expertise", "Expertise"),
                    ("solutions", "Solutions"),
                    ("knowledge", "Knowledge"),
                    ("blog", "Blog"),
                    ("tools", "Tools"),
                    ("contact", "Contact"),
                    ("book", "Book"),
                    ("privacy", "Privacy"),
                    ("cookiePolicy", "Cookie policy"),
                    ("terms", "Terms"),
                ],
                max_length=50,
            ),
        ),
        migrations.RunPython(apply_audit_texts, revert_audit_texts),
    ]
