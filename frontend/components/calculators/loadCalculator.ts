import type { ComponentType } from 'react';
import type { CalculatorProps, CalculatorSlug } from './index';

/** Единый реестр: новый калькулятор — одна строка здесь, без дублирования разметки страницы. */
const loaders: Record<
  CalculatorSlug,
  () => Promise<{ default: ComponentType<CalculatorProps> }>
> = {
  'gas-flow': () =>
    import('./GasFlowCalculator').then((m) => ({
      default: m.GasFlowCalculator,
    })),
  'shielding-gas': () =>
    import('./ShieldingGasCalculator').then((m) => ({
      default: m.ShieldingGasCalculator,
    })),
};

export async function loadCalculator(
  slug: CalculatorSlug
): Promise<ComponentType<CalculatorProps> | null> {
  const load = loaders[slug];
  if (!load) return null;
  const mod = await load();
  return mod.default ?? null;
}
