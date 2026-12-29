import type { CalculatorSlug } from './index';

export type CalculatorStaticExampleLabels = {
  material: string;
  process: string;
  thickness: string;
  gas: string;
  result: string;
  flowExample: string;
  volumeExample: string;
  cylinderExample: string;
  scoreExample: string;
};

type Props = {
  slug: CalculatorSlug;
  className?: string;
  labels: CalculatorStaticExampleLabels;
};

/** Статичная мини-инфографика: числа и схемы без привязки к вводу; пояснение — в подписи страницы. */
export function CalculatorStaticExample({
  slug,
  className = '',
  labels,
}: Props) {
  return (
    <div
      className={`rounded-lg border border-foreground/10 bg-background/50 p-4 ${className}`}
      role="img"
      aria-hidden
    >
      {slug === 'gas-flow' && <GasFlowExample labels={labels} />}
      {slug === 'shielding-gas' && <ShieldingGasExample labels={labels} />}
    </div>
  );
}

function GasFlowExample({ labels }: { labels: CalculatorStaticExampleLabels }) {
  return (
    <svg
      viewBox="0 0 320 140"
      className="h-auto w-full max-w-md"
      xmlns="http://www.w3.org/2000/svg"
    >
      <rect
        x="16"
        y="24"
        width="288"
        height="88"
        rx="6"
        className="fill-foreground/5 stroke-foreground/15"
        strokeWidth="1"
      />
      <text x="28" y="48" className="fill-foreground/80 text-[11px]">
        {labels.flowExample}
      </text>
      <text x="28" y="68" className="fill-foreground/60 text-[10px]">
        {labels.volumeExample}
      </text>
      <rect
        x="28"
        y="78"
        width="200"
        height="22"
        rx="3"
        className="fill-sky-500/25"
      />
      <text x="36" y="94" className="fill-foreground/75 text-[10px]">
        {labels.cylinderExample}
      </text>
    </svg>
  );
}

function ShieldingGasExample({
  labels,
}: {
  labels: CalculatorStaticExampleLabels;
}) {
  const steps = [
    { x: 32, label: labels.material, state: 'completed' as const },
    { x: 88, label: labels.process, state: 'completed' as const },
    { x: 144, label: labels.thickness, state: 'active' as const },
    { x: 200, label: labels.gas, state: 'pending' as const },
    { x: 256, label: labels.result, state: 'pending' as const },
  ];

  return (
    <svg
      viewBox="0 0 320 132"
      className="h-auto w-full max-w-md"
      xmlns="http://www.w3.org/2000/svg"
    >
      <rect
        x="16"
        y="16"
        width="288"
        height="6"
        rx="3"
        className="fill-foreground/10"
      />
      <rect
        x="16"
        y="16"
        width="172"
        height="6"
        rx="3"
        className="fill-orange-500/80"
      />
      {steps.map((step, index) => {
        const next = steps[index + 1];
        const circleClass =
          step.state === 'active'
            ? 'fill-orange-500/20 stroke-orange-500'
            : step.state === 'completed'
              ? 'fill-emerald-500/25 stroke-emerald-500'
              : 'fill-foreground/5 stroke-foreground/25';
        const textClass =
          step.state === 'active'
            ? 'fill-orange-500 font-medium'
            : step.state === 'completed'
              ? 'fill-foreground/70'
              : 'fill-foreground/45';
        return (
          <g key={`${step.x}-${step.label}`}>
            {next && (
              <line
                x1={step.x + 14}
                y1="52"
                x2={next.x - 14}
                y2="52"
                className={
                  step.state === 'completed'
                    ? 'stroke-emerald-500/50'
                    : 'stroke-foreground/15'
                }
                strokeWidth="1.5"
              />
            )}
            <circle
              cx={step.x}
              cy="52"
              r="14"
              className={circleClass}
              strokeWidth="1.5"
            />
            <text
              x={step.x}
              y="56"
              textAnchor="middle"
              className={`text-[10px] font-semibold ${textClass}`}
            >
              {index + 1}
            </text>
            <text
              x={step.x}
              y="82"
              textAnchor="middle"
              className={`text-[8px] ${textClass}`}
            >
              {step.label}
            </text>
          </g>
        );
      })}
      <rect
        x="196"
        y="96"
        width="108"
        height="24"
        rx="4"
        className="fill-foreground/5 stroke-foreground/12"
        strokeWidth="1"
      />
      <text x="206" y="112" className="fill-foreground/55 text-[8px]">
        {labels.scoreExample}
      </text>
    </svg>
  );
}
