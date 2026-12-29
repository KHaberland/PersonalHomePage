'use client';

import { usePathname, Link } from '@/i18n/navigation';
import { useLocale } from 'next-intl';

const locales = [
  { code: 'en' as const, label: 'EN' },
  { code: 'ru' as const, label: 'RU' },
  { code: 'lv' as const, label: 'LV' },
];

type LanguageSwitcherProps = {
  ariaLabel?: string;
  compact?: boolean;
};

export function LanguageSwitcher({
  ariaLabel,
  compact = false,
}: LanguageSwitcherProps) {
  const pathname = usePathname();
  const currentLocale = useLocale();

  return (
    <nav
      className={`flex shrink-0 ${compact ? 'gap-0.5' : 'gap-1.5'}`}
      aria-label={ariaLabel ?? 'Language'}
    >
      {locales.map(({ code, label }) => (
        <Link
          key={code}
          href={pathname || '/'}
          locale={code}
          className={`rounded font-medium leading-tight transition-colors ${
            compact ? 'px-1.5 py-0.5 text-xs' : 'px-2 py-0.5 text-sm'
          } ${
            currentLocale === code
              ? 'bg-accent-orange text-white'
              : 'bg-surface text-foreground/80 hover:bg-surface/80'
          }`}
        >
          {label}
        </Link>
      ))}
    </nav>
  );
}
