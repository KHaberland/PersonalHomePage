import type { ReactNode } from 'react';

import { CmsText } from '@/components/cms/CmsText';

/** Server-page helper: wrap CMS string with optional Site → Admin badge. */
export function cmsText(
  page: string,
  block: string,
  key: string,
  value: string
): ReactNode {
  if (!value) {
    return value;
  }

  return (
    <CmsText page={page} block={block} cmsKey={key}>
      {value}
    </CmsText>
  );
}

/** Rich HTML from CMS (lists/paragraphs) with optional Site → Admin badge. */
export function cmsHtml(
  page: string,
  block: string,
  key: string,
  html: string
): ReactNode {
  if (!html) {
    return html;
  }

  return (
    <CmsText page={page} block={block} cmsKey={key} className="block">
      <div
        className="cms-rich-text"
        dangerouslySetInnerHTML={{ __html: html }}
      />
    </CmsText>
  );
}
