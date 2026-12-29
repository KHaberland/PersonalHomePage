import { GasResultCard } from './GasResultCard';
import { WizardBackButton } from './WizardBackButton';
import type { WizardStepProps } from './types';

type StepResultProps = WizardStepProps & {
  onReset: () => void;
};

function comparisonGridClass(count: number): string {
  if (count <= 1) return 'grid gap-4 grid-cols-1';
  if (count === 2) return 'grid gap-4 grid-cols-1 md:grid-cols-2';
  return 'grid gap-4 grid-cols-1 md:grid-cols-2 lg:grid-cols-3';
}

export function StepResult({
  calculator,
  text,
  onBack,
  onReset,
}: StepResultProps) {
  const availableGases = calculator.getAvailableGases();
  const selectedGasId = calculator.selectedGas;

  if (!selectedGasId || availableGases.length === 0) {
    return (
      <p className="text-red-400">
        {text(
          'shieldingGas.wizard.errorGasNotFound',
          'Error: gas information not found'
        )}
      </p>
    );
  }

  return (
    <>
      <div className={comparisonGridClass(availableGases.length)}>
        {availableGases.map((gas) => (
          <GasResultCard
            key={gas.id}
            gasId={gas.id}
            selected={gas.id === selectedGasId}
            calculator={calculator}
            text={text}
          />
        ))}
      </div>

      <p className="caption mt-4 text-foreground/65">
        {text(
          'shieldingGas.wizard.scoreNote',
          'Assessment is based on a relative 1–5 scale for welding mixtures, where 1 is the worst and 5 is the best.'
        )}
      </p>

      <div className="mt-6 flex flex-wrap gap-3">
        <button type="button" onClick={onReset} className="btn-primary">
          {text('shieldingGas.wizard.reset', 'Start over')}
        </button>
        <WizardBackButton
          label={text('shieldingGas.wizard.back', 'Back')}
          onClick={onBack}
          className=""
        />
      </div>
    </>
  );
}
