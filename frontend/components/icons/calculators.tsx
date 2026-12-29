import type { SVGProps } from 'react';

type IconProps = SVGProps<SVGSVGElement> & { title?: string };

const base = 'inline-block shrink-0 text-current';

/**
 * Shielding Gas Selection Calculator — исходный рисунок.
 * Контур красится в currentColor, как линии прежней иконки.
 */
export function IconShieldingGasCalculator({
  className,
  title,
  ...p
}: IconProps) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox="0 0 24 24"
      fill="none"
      className={className ?? base}
      aria-hidden={title ? undefined : true}
      role={title ? 'img' : undefined}
      {...p}
    >
      {title ? <title>{title}</title> : null}
      <defs>
        <mask
          id="icon-shielding-gas-calculator-mask"
          maskUnits="userSpaceOnUse"
          x="0"
          y="0"
          width="24"
          height="24"
          style={{ maskType: 'alpha' }}
        >
          <image
            href="/images/icons/shielding-gas-calculator-mark.png"
            width="24"
            height="24"
            preserveAspectRatio="xMidYMid meet"
          />
        </mask>
      </defs>
      <rect
        width="24"
        height="24"
        fill="currentColor"
        mask="url(#icon-shielding-gas-calculator-mask)"
      />
    </svg>
  );
}
