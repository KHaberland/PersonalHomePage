import { notFound } from 'next/navigation';
import { Link } from '@/i18n/navigation';
import { setRequestLocale } from 'next-intl/server';
import { getTranslations } from 'next-intl/server';
import { getTools } from '@/lib/api';
import { CALCULATOR_SLUGS, isCalculatorSlug } from '@/components/calculators';
import { loadCalculator } from '@/components/calculators/loadCalculator';
import { CalculatorStaticExample } from '@/components/calculators/CalculatorStaticExample';
import { Section } from '@/components/Section';
import type { Lang } from '@/lib/api-types';
import {
  getCalculatorChromeText,
  getCalculatorPageText,
  getCalculatorProps,
  getShieldingGasWizardText,
} from '@/lib/calculator-content';
import { getCmsPage } from '@/lib/cms-content';
import { buildFallbackTools } from '@/lib/fallback-content';
import { localizeCalculator } from '@/lib/localize-calculator';
import { createPageMetadata } from '@/lib/metadata';

export function generateStaticParams() {
  return CALCULATOR_SLUGS.map((slug) => ({ slug }));
}

const fallbackTools: { name: string; slug: string }[] = [
  { name: 'Shielding Gas Calculator', slug: 'shielding-gas' },
  { name: 'Gas Flow Calculator', slug: 'gas-flow' },
];

const STATIC_EXAMPLE_COPY = {
  en: {
    material: 'Material',
    process: 'Process',
    thickness: 'Thickness',
    gas: 'Gas',
    result: 'Result',
    flowExample: '12 L/min × 45 min',
    volumeExample: '→ ≈ 540 L',
    cylinderExample: 'e.g. 10 m³ cylinder',
    scoreExample: 'ISO · score 1–5',
  },
  ru: {
    material: 'Материал',
    process: 'Процесс',
    thickness: 'Толщина',
    gas: 'Газ',
    result: 'Результат',
    flowExample: '12 л/мин × 45 мин',
    volumeExample: '→ ≈ 540 л',
    cylinderExample: 'напр. баллон 10 м³',
    scoreExample: 'ISO · оценка 1–5',
  },
  lv: {
    material: 'Materiāls',
    process: 'Process',
    thickness: 'Biezums',
    gas: 'Gāze',
    result: 'Rezultāts',
    flowExample: '12 l/min × 45 min',
    volumeExample: '→ ≈ 540 l',
    cylinderExample: 'piem., 10 m³ balons',
    scoreExample: 'ISO · vērtējums 1–5',
  },
} as const;

type Props = {
  params: Promise<{ locale: string; slug: string }>;
};

function langFromLocale(locale: string): Lang {
  return locale === 'en' || locale === 'ru' || locale === 'lv'
    ? (locale as Lang)
    : 'en';
}

export async function generateMetadata({ params }: Props) {
  const { locale, slug } = await params;
  if (!isCalculatorSlug(slug)) return {};
  const lang = langFromLocale(locale);
  const tHome = await getTranslations({ locale, namespace: 'home' });
  const fallbackLocalized = buildFallbackTools(tHome);
  const apiTools = await getTools(lang).catch(() => []);
  const tool =
    apiTools.find((t) => t.slug === slug) ??
    fallbackLocalized.find((t) => t.slug === slug) ??
    fallbackTools.find((t) => t.slug === slug);
  const toolName = tool
    ? localizeCalculator(tool, fallbackLocalized, lang).name
    : slug;
  const t = await getTranslations({ locale, namespace: 'seo' });
  const baseDesc = t('toolsDescription');
  return createPageMetadata({
    locale,
    title: toolName,
    description: `${toolName}. ${baseDesc}`,
    path: `/tools/${slug}`,
  });
}

export default async function CalculatorPage({ params }: Props) {
  const { locale, slug } = await params;
  setRequestLocale(locale);
  const lang = langFromLocale(locale);

  if (!isCalculatorSlug(slug)) {
    notFound();
  }

  const [tHome, apiTools, content] = await Promise.all([
    getTranslations({ locale, namespace: 'home' }),
    getTools(lang).catch(() => []),
    getCmsPage('calculators', locale),
  ]);
  const fallbackLocalized = buildFallbackTools(tHome);
  const rawTool =
    apiTools.find((t) => t.slug === slug) ??
    fallbackLocalized.find((t) => t.slug === slug) ??
    fallbackTools.find((t) => t.slug === slug);
  const tool = rawTool
    ? localizeCalculator(rawTool, fallbackLocalized, lang)
    : undefined;

  const CalculatorComponent = await loadCalculator(slug);
  if (!CalculatorComponent) notFound();

  const calculatorFallback = () => '';
  const pageText = getCalculatorPageText(content, slug, calculatorFallback);
  const chromeText = getCalculatorChromeText(content, calculatorFallback);
  const calculatorProps = getCalculatorProps(content, slug, calculatorFallback);
  const wizardText = getShieldingGasWizardText(content, calculatorFallback);
  const exampleCopy = STATIC_EXAMPLE_COPY[lang];
  const exampleLabels = {
    material: wizardText.stepMaterial || exampleCopy.material,
    process: wizardText.stepProcess || exampleCopy.process,
    thickness: wizardText.stepThickness || exampleCopy.thickness,
    gas: wizardText.stepGas || exampleCopy.gas,
    result: wizardText.stepResult || exampleCopy.result,
    flowExample: exampleCopy.flowExample,
    volumeExample: exampleCopy.volumeExample,
    cylinderExample: exampleCopy.cylinderExample,
    scoreExample: exampleCopy.scoreExample,
  };

  return (
    <Section container="narrow" bordered={false} scrollMargin={false}>
      <h1 className="heading-1 mb-4 text-accent-orange">
        {tool?.name ?? slug}
      </h1>
      <p className="lead mb-8 max-w-3xl">{pageText.lead}</p>

      <section
        className="card-subtle mb-8"
        aria-labelledby="calc-example-heading"
      >
        <p className="caption mb-1 font-medium uppercase tracking-wide">
          {chromeText.exampleSectionTitle}
        </p>
        <h2
          id="calc-example-heading"
          className="heading-3 mb-3 text-foreground"
        >
          {pageText.exampleTitle}
        </h2>
        <p className="caption mb-4">{pageText.exampleCaption}</p>
        <CalculatorStaticExample slug={slug} labels={exampleLabels} />
      </section>

      <section
        className="card-accent mb-8"
        aria-labelledby="calc-engineering-note-heading"
      >
        <h2
          id="calc-engineering-note-heading"
          className="heading-3 mb-2 text-foreground"
        >
          {chromeText.engineeringNoteTitle}
        </h2>
        <p className="text-sm leading-relaxed text-foreground/80">
          {chromeText.engineeringNote}
        </p>
      </section>

      <div className="card p-6">
        <CalculatorComponent {...calculatorProps} />
      </div>

      <section className="card-subtle mt-8">
        <h2 className="heading-3 mb-2 text-foreground">
          {chromeText.validationCtaTitle}
        </h2>
        <p className="text-sm leading-relaxed text-foreground/80">
          {chromeText.validationCtaText}
        </p>
        <Link href="/contact" className="link-accent mt-4 inline-block text-sm">
          {chromeText.validationCta} →
        </Link>
      </section>
    </Section>
  );
}
