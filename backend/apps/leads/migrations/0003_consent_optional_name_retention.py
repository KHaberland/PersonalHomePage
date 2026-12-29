from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("leads", "0002_brevo_sync_fields"),
    ]

    operations = [
        migrations.AlterField(
            model_name="articlequestion",
            name="name",
            field=models.CharField(blank=True, max_length=255),
        ),
        migrations.AlterField(
            model_name="contactinquiry",
            name="name",
            field=models.CharField(blank=True, max_length=255),
        ),
        migrations.AddField(
            model_name="subscriberreference",
            name="consent_given_at",
            field=models.DateTimeField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name="subscriberreference",
            name="consent_locale",
            field=models.CharField(
                blank=True,
                choices=[("en", "English"), ("ru", "Русский"), ("lv", "Latviešu")],
                max_length=5,
            ),
        ),
        migrations.AddField(
            model_name="subscriberreference",
            name="consent_source",
            field=models.CharField(blank=True, max_length=32),
        ),
        migrations.AddField(
            model_name="subscriberreference",
            name="consent_text_version",
            field=models.CharField(blank=True, max_length=64),
        ),
        migrations.AddField(
            model_name="subscriberreference",
            name="consent_page_path",
            field=models.CharField(blank=True, max_length=512),
        ),
    ]
