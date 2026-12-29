'use client';

import { useEffect, useRef } from 'react';
import { Link } from '@/i18n/navigation';
import { useCookieConsent } from '@/lib/cookie-consent/context';

export function CookieBanner() {
  const { labels, showBanner, acceptAll, rejectAll, openPreferences } =
    useCookieConsent();
  const bannerRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const root = document.documentElement;
    if (!showBanner) {
      root.style.removeProperty('--cookie-banner-offset');
      return;
    }

    const updateOffset = () => {
      const height = (bannerRef.current?.offsetHeight ?? 0) + 16;
      root.style.setProperty('--cookie-banner-offset', `${height}px`);
    };

    updateOffset();
    window.addEventListener('resize', updateOffset);
    return () => {
      window.removeEventListener('resize', updateOffset);
      root.style.removeProperty('--cookie-banner-offset');
    };
  }, [showBanner]);

  if (!showBanner) {
    return null;
  }

  return (
    <div
      ref={bannerRef}
      className="fixed bottom-0 inset-x-0 z-50 p-2 sm:p-3"
      role="dialog"
      aria-label={labels.modalTitle}
      aria-describedby="cookie-banner-desc"
    >
      <div className="card mx-auto max-w-4xl border border-border">
        <div className="p-2.5 sm:p-3">
          <p
            id="cookie-banner-desc"
            className="text-xs leading-snug text-foreground/90"
          >
            {labels.bannerText}{' '}
            <Link href="/cookie-policy" className="link-accent hover:underline">
              {labels.cookiePolicyLink}
            </Link>
          </p>

          <div className="mt-2 flex flex-wrap gap-2">
            <button
              type="button"
              className="btn-primary btn-sm flex-1 whitespace-nowrap sm:flex-none"
              onClick={acceptAll}
            >
              {labels.acceptAll}
            </button>
            <button
              type="button"
              className="btn-secondary btn-sm flex-1 whitespace-nowrap sm:flex-none"
              onClick={rejectAll}
            >
              {labels.rejectAll}
            </button>
            <button
              type="button"
              className="btn-secondary btn-sm flex-1 whitespace-nowrap sm:flex-none"
              onClick={openPreferences}
            >
              {labels.managePreferences}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
