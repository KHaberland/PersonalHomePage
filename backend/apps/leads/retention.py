"""Сроки хранения персональных данных заявок, подписок и журнала."""

from datetime import timedelta

from django.utils import timezone

from .models import ArticleQuestion, ContactInquiry, LeadEvent, SubscriberReference

# Заявки с контактной формы и вопросы к статьям.
INQUIRY_RETENTION_DAYS = 730
QUESTION_RETENTION_DAYS = 730
# Неподтверждённая подписка (ожидание double opt-in).
UNCONFIRMED_SUBSCRIBER_DAYS = 30
# Запись об отписке и доказательство прежнего согласия.
UNSUBSCRIBED_RETENTION_DAYS = 1095
# Журнал событий форм и рассылки.
LEAD_EVENT_RETENTION_DAYS = 730
# Резервные копии появятся после выбора хостинга.
BACKUP_RETENTION_DAYS = 30

CONSENT_TEXT_VERSION = "newsletter-consent-v1"


def purge_expired_leads(*, now=None) -> dict[str, int]:
    now = now or timezone.now()

    inquiries_deleted, _ = ContactInquiry.objects.filter(
        created_at__lt=now - timedelta(days=INQUIRY_RETENTION_DAYS)
    ).delete()
    questions_deleted, _ = ArticleQuestion.objects.filter(
        created_at__lt=now - timedelta(days=QUESTION_RETENTION_DAYS)
    ).delete()
    unconfirmed_deleted, _ = SubscriberReference.objects.filter(
        doi_confirmed=False,
        created_at__lt=now - timedelta(days=UNCONFIRMED_SUBSCRIBER_DAYS),
    ).delete()
    unsubscribed_deleted, _ = SubscriberReference.objects.filter(
        newsletter=False,
        updated_at__lt=now - timedelta(days=UNSUBSCRIBED_RETENTION_DAYS),
    ).delete()
    events_deleted, _ = LeadEvent.objects.filter(
        created_at__lt=now - timedelta(days=LEAD_EVENT_RETENTION_DAYS)
    ).delete()

    return {
        "inquiries": inquiries_deleted,
        "questions": questions_deleted,
        "unconfirmed_subscribers": unconfirmed_deleted,
        "unsubscribed_subscribers": unsubscribed_deleted,
        "events": events_deleted,
    }
