'use client';

import type { KeyboardEvent, MouseEvent, ReactNode } from 'react';
import { useEffect, useState } from 'react';

import {
  isCmsEditEnabled,
  isLocalhostHostname,
  openSiteTextBlockAdmin,
} from '@/lib/cms-edit';

type CmsTextProps = {
  page: string;
  block: string;
  cmsKey: string;
  children: ReactNode;
  className?: string;
};

function canShowCmsEditBadge(): boolean {
  return isCmsEditEnabled() && isLocalhostHostname(window.location.hostname);
}

export function CmsText({
  page,
  block,
  cmsKey,
  children,
  className = '',
}: CmsTextProps) {
  const [showBadge, setShowBadge] = useState(false);

  useEffect(() => {
    setShowBadge(canShowCmsEditBadge());
  }, []);

  if (!showBadge) {
    return <>{children}</>;
  }

  const label = `${page}.${block}.${cmsKey}`;

  const openAdmin = (event: MouseEvent | KeyboardEvent) => {
    event.preventDefault();
    event.stopPropagation();
    void openSiteTextBlockAdmin(page, block, cmsKey);
  };

  // span (not button): CmsText often wraps labels inside <button>/<a>; nested <button> breaks HTML + hydration
  return (
    <span className={`group/cms relative ${className || 'inline'}`.trim()}>
      {children}
      <span
        role="button"
        tabIndex={0}
        title="Редактировать в Django Admin"
        className="absolute inset-0 z-20 flex cursor-pointer items-center overflow-hidden rounded bg-amber-200/95 px-1 text-[10px] font-mono leading-none text-amber-950 opacity-0 pointer-events-none transition-opacity group-hover/cms:pointer-events-auto group-hover/cms:opacity-100 group-focus-within/cms:pointer-events-auto group-focus-within/cms:opacity-100 print:hidden"
        onClick={openAdmin}
        onKeyDown={(event) => {
          if (event.key === 'Enter' || event.key === ' ') {
            openAdmin(event);
          }
        }}
      >
        {label} ✎
      </span>
    </span>
  );
}
