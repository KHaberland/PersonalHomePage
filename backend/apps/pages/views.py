from django.conf import settings
from django.http import Http404
from django.urls import reverse
from urllib.parse import urlencode

from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import (
    About,
    Book,
    Contact,
    Experience,
    HomeBusinessOutcomeCard,
    HomeBusinessOutcomesIntro,
    HomeTechnicalSkillCard,
    HomeTechnicalSkillsIntro,
    SEOMetadata,
    SiteTextBlock,
    SolutionSection,
    column_to_list_prefix,
    section_to_block_name,
)
from .serializers import (
    AboutSerializer,
    BookSerializer,
    ContactSerializer,
    ExperienceSerializer,
    HomeBusinessOutcomeCardSerializer,
    HomeTechnicalSkillCardSerializer,
    SEOMetadataSerializer,
    _localized_text,
)


class AboutView(generics.RetrieveAPIView):
    """GET /api/about - Get about page content (first record)."""

    serializer_class = AboutSerializer

    def get_object(self):
        obj = About.objects.first()
        if obj is None:
            raise Http404("About content not found")
        return obj

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context["lang"] = self.request.query_params.get("lang", "en")
        return context


class ExperienceListView(generics.ListAPIView):
    """GET /api/experience - List experience timeline."""

    queryset = Experience.objects.all()
    serializer_class = ExperienceSerializer

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context["lang"] = self.request.query_params.get("lang", "en")
        return context


class BookView(generics.RetrieveAPIView):
    """GET /api/book - Get book page content (first record)."""

    serializer_class = BookSerializer

    def get_object(self):
        obj = Book.objects.first()
        if obj is None:
            raise Http404("Book content not found")
        return obj

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context["lang"] = self.request.query_params.get("lang", "en")
        return context


class ContactView(generics.RetrieveAPIView):
    """GET /api/contact - Get contact info (first record)."""

    serializer_class = ContactSerializer

    def get_object(self):
        obj = Contact.objects.first()
        if obj is None:
            raise Http404("Contact info not found")
        return obj


def _localized_field(obj, lang, field_prefix="text"):
    """Localized string from *_{en,ru,lv} fields (same fallback as SiteTextBlock)."""
    en_text = getattr(obj, f"{field_prefix}_en", None) or ""
    if lang == "en":
        return en_text

    localized_text = getattr(obj, f"{field_prefix}_{lang}", None) or ""
    if localized_text.strip():
        return localized_text
    return en_text


def build_solution_section_blocks(lang):
    """Build section_* dict blocks from SolutionSection models for API response."""
    blocks = {}
    sections = SolutionSection.objects.prefetch_related(
        "column_groups__bullets"
    ).order_by("order", "item_key")

    for section in sections:
        block_name = section_to_block_name(section.item_key)
        block_content = {"title": _localized_field(section, lang, "title")}

        for group in section.column_groups.all():
            prefix = column_to_list_prefix(group.column)
            for bullet in group.bullets.order_by("order"):
                key = f"{prefix}_{bullet.order}"
                block_content[key] = _localized_field(bullet, lang, "text")

        blocks[block_name] = block_content

    return blocks


def build_solutions_edit_map():
    """Map section item_key and list prefix to Django Admin object ids."""
    sections = {}
    for section in SolutionSection.objects.prefetch_related("column_groups").order_by(
        "order", "item_key"
    ):
        columns = {}
        for group in section.column_groups.all():
            columns[column_to_list_prefix(group.column)] = group.pk
        sections[section.item_key] = {
            "sectionId": section.pk,
            "columns": columns,
        }
    return {"sections": sections}


class PageContentView(APIView):
    """GET /api/content/page/{page}/ — CMS text grouped by page section."""

    allowed_languages = {"en", "ru", "lv"}

    def get(self, request, page):
        lang = request.query_params.get("lang", "en")
        if lang not in self.allowed_languages:
            lang = "en"

        content = {}
        blocks_qs = SiteTextBlock.objects.filter(page=page).order_by("block", "key")
        if page == "solutions":
            blocks_qs = blocks_qs.exclude(block__startswith="section_")

        for block in blocks_qs:
            section = content.setdefault(block.block, {})
            section[block.key] = _localized_field(block, lang)

        if page == "solutions":
            content.update(build_solution_section_blocks(lang))

        return Response(content)


class SolutionsEditMapView(APIView):
    """GET /api/content/solutions-edit-map/ — ids for CMS dev-edit badges."""

    def get(self, request):
        return Response(build_solutions_edit_map())


class CmsAdminLinkView(APIView):
    """GET /api/content/admin-link/ — dev-only direct admin URL for SiteTextBlock."""

    def get(self, request):
        if not settings.DEBUG:
            raise Http404()

        page = request.query_params.get("page")
        block = request.query_params.get("block")
        key = request.query_params.get("key")

        if not page or not block or not key:
            return Response(
                {"detail": "page, block and key are required"},
                status=400,
            )

        obj = SiteTextBlock.objects.filter(page=page, block=block, key=key).first()
        if obj:
            url = request.build_absolute_uri(
                reverse("admin:pages_sitetextblock_change", args=[obj.pk])
            )
        else:
            qs = urlencode({"page__exact": page, "block__exact": block, "q": key})
            url = request.build_absolute_uri(f"/manage/pages/sitetextblock/?{qs}")

        return Response({"url": url})


class SEOMetadataView(generics.RetrieveAPIView):
    """GET /api/content/seo/{page}/ — localized SEO metadata."""

    serializer_class = SEOMetadataSerializer
    allowed_languages = {"en", "ru", "lv"}

    def get_object(self):
        lang = self.request.query_params.get("lang", "en")
        if lang not in self.allowed_languages:
            lang = "en"

        obj = SEOMetadata.objects.filter(
            page=self.kwargs["page"], language=lang
        ).first()
        if obj is None:
            raise Http404("SEO metadata not found")
        return obj


class HomeTechnicalSkillsView(APIView):
    """GET /api/home-technical-skills/ — блок «Технические навыки» на главной."""

    def get(self, request):
        lang = request.query_params.get("lang", "en")
        intro = HomeTechnicalSkillsIntro.objects.first()
        items = HomeTechnicalSkillCard.objects.order_by("order")
        ctx = {"lang": lang}
        lead = _localized_text(intro, "lead", lang) if intro else ""
        return Response(
            {
                "technical_lead": lead,
                "items": HomeTechnicalSkillCardSerializer(
                    items, many=True, context=ctx
                ).data,
            }
        )


class HomeBusinessOutcomesView(APIView):
    """GET /api/home-business-outcomes/ — блок «Business outcomes» на главной."""

    def get(self, request):
        lang = request.query_params.get("lang", "en")
        intro = HomeBusinessOutcomesIntro.objects.first()
        items = HomeBusinessOutcomeCard.objects.order_by("order")
        ctx = {"lang": lang}
        subtitle = _localized_text(intro, "subtitle", lang) if intro else ""
        lead = _localized_text(intro, "lead", lang) if intro else ""
        return Response(
            {
                "business_subtitle": subtitle,
                "business_lead": lead,
                "items": HomeBusinessOutcomeCardSerializer(
                    items, many=True, context=ctx
                ).data,
            }
        )
