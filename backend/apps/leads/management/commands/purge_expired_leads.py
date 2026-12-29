from django.core.management.base import BaseCommand

from apps.leads.retention import purge_expired_leads


class Command(BaseCommand):
    help = (
        "Delete inquiries, questions, subscribers, and lead events "
        "past retention periods."
    )

    def handle(self, *args, **options):
        result = purge_expired_leads()
        self.stdout.write(
            self.style.SUCCESS(
                "Purged expired leads: "
                f"inquiries={result['inquiries']}, "
                f"questions={result['questions']}, "
                f"unconfirmed_subscribers={result['unconfirmed_subscribers']}, "
                f"unsubscribed_subscribers={result['unsubscribed_subscribers']}, "
                f"events={result['events']}"
            )
        )
