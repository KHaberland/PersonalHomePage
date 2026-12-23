export const CALCULATOR_SLUGS = ['gas-flow', 'shielding-gas'] as const;

export type CalculatorSlug = (typeof CALCULATOR_SLUGS)[number];

export type CalculatorTextMap = Record<string, string>;

export type CalculatorProps = {
  texts?: CalculatorTextMap;
};

export function isCalculatorSlug(slug: string): slug is CalculatorSlug {
  return (CALCULATOR_SLUGS as readonly string[]).includes(slug);
}
