import { ScoreDisplay } from './ScoreDisplay';
import type { Calculator } from '@/lib/shielding-gas/calculator';
import type { WizardStepProps } from './types';

type GasResultCardProps = {
  gasId: string;
  selected: boolean;
  calculator: Calculator;
  text: WizardStepProps['text'];
};

export function GasResultCard({
  gasId,
  selected,
  calculator,
  text,
}: GasResultCardProps) {
  const gasInfo = calculator.getGasInfoById(gasId);
  if (!gasInfo) {
    return null;
  }

  const criteriaData = calculator.getCriteriaForGas(gasId);
  const averageScore = calculator.getCriteriaAverageScore(gasId);
  const isoShort = gasInfo.isoStandard?.replace('ISO EN 14175: ', '') ?? '';
  const isoFull = (gasInfo.isoStandardFull ?? '').trim();
  const isoText = isoFull ? `${isoShort} — ${isoFull}` : isoShort;

  return (
    <article
      className={`sg-gas-compare-card overflow-hidden rounded-lg border ${
        selected
          ? 'sg-gas-compare-card-selected border-[color-mix(in_srgb,var(--accent-orange)_55%,transparent)]'
          : 'border-[color-mix(in_srgb,var(--foreground)_10%,transparent)]'
      }`}
      aria-current={selected ? 'true' : undefined}
    >
      <div
        className={`px-3 py-2.5 ${
          selected
            ? 'bg-[color-mix(in_srgb,var(--accent-orange)_90%,black)]'
            : 'bg-[color-mix(in_srgb,var(--foreground)_8%,transparent)]'
        }`}
      >
        <h3
          className={`text-sm font-semibold leading-snug ${
            selected ? 'text-white' : 'text-foreground'
          }`}
        >
          {gasInfo.name}
        </h3>
      </div>
      <div className="space-y-3 p-3">
        {isoText && (
          <p className="text-xs text-foreground">
            <span className="font-semibold">
              {text(
                'shieldingGas.wizard.isoLabel',
                'ISO EN 14175 designation:'
              )}
            </span>{' '}
            {isoText}
          </p>
        )}

        {criteriaData && criteriaData.criteria.length > 0 && (
          <div className="space-y-2">
            {criteriaData.criteria.map((criterion) => (
              <div key={criterion.id} className="space-y-1">
                <span className="block text-xs font-medium text-foreground">
                  {criterion.label}
                </span>
                <ScoreDisplay score={criteriaData.scores[criterion.id]} />
              </div>
            ))}
          </div>
        )}

        {averageScore !== null && (
          <p className="text-xs text-foreground">
            <span className="font-semibold">
              {text('shieldingGas.wizard.totalScoreLabel', 'Overall score:')}
            </span>{' '}
            {averageScore.toFixed(1)}
          </p>
        )}

        {gasInfo.application && (
          <div>
            <p className="text-xs font-semibold text-foreground">
              {text(
                'shieldingGas.wizard.applicationLabel',
                'Main application:'
              )}
            </p>
            <p className="mt-1 text-xs leading-relaxed text-foreground/80">
              {gasInfo.application}
            </p>
          </div>
        )}
      </div>
    </article>
  );
}
