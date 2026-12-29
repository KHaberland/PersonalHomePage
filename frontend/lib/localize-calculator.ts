import type { Lang } from '@/lib/api-types';

const ENGLISH_TOOL_NAMES = new Set([
  'Gas Flow Calculator',
  'Shielding Gas Calculator',
]);

type LocalizableTool = {
  slug: string;
  name: string;
  description?: string;
};

/** Если API ещё отдаёт английское имя на RU/LV, берём локализованный fallback. */
export function localizeCalculator<T extends LocalizableTool>(
  tool: T,
  fallbackTools: LocalizableTool[],
  lang: Lang
): T {
  if (lang === 'en') {
    return tool;
  }

  const fallback = fallbackTools.find((item) => item.slug === tool.slug);
  if (!fallback) {
    return tool;
  }

  const nameLooksEnglish =
    !tool.name.trim() || ENGLISH_TOOL_NAMES.has(tool.name.trim());
  const description = tool.description ?? '';
  const descriptionLooksEnglish =
    !description.trim() ||
    description === 'Calculate gas consumption and cylinder duration';

  return {
    ...tool,
    name: nameLooksEnglish ? fallback.name : tool.name,
    description: descriptionLooksEnglish
      ? (fallback.description ?? description)
      : description,
  };
}
