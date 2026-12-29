import type { SVGProps } from 'react';

type IconProps = SVGProps<SVGSVGElement> & { title?: string };

const base = 'inline-block shrink-0 text-current';

/** MIG/MAG — горелка (исходный рисунок, цвет как .card:hover border) */
export function IconCompetencyMigMag({ className, title, ...p }: IconProps) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox="0 0 24 24"
      fill="none"
      className={['inline-block shrink-0', className].filter(Boolean).join(' ')}
      aria-hidden={title ? undefined : true}
      role={title ? 'img' : undefined}
      {...p}
      style={{ color: 'var(--accent-orange)' }}
    >
      {title ? <title>{title}</title> : null}
      <defs>
        <mask
          id="icon-expertise-mig-mag-torch-mask"
          maskUnits="userSpaceOnUse"
          x="0"
          y="0"
          width="24"
          height="24"
          style={{ maskType: 'alpha' }}
        >
          <image
            href="/images/icons/mig-mag-torch.png"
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
        mask="url(#icon-expertise-mig-mag-torch-mask)"
      />
    </svg>
  );
}

/** TIG — контроль качества (исходный рисунок, цвет как .card:hover border) */
export function IconCompetencyTig({ className, title, ...p }: IconProps) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox="0 0 24 24"
      fill="none"
      className={['inline-block shrink-0', className].filter(Boolean).join(' ')}
      aria-hidden={title ? undefined : true}
      role={title ? 'img' : undefined}
      {...p}
      style={{ color: 'var(--accent-orange)' }}
    >
      {title ? <title>{title}</title> : null}
      <defs>
        <mask
          id="icon-expertise-tig-quality-mask"
          maskUnits="userSpaceOnUse"
          x="0"
          y="0"
          width="24"
          height="24"
          style={{ maskType: 'alpha' }}
        >
          <image
            href="/images/icons/tig-quality.png"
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
        mask="url(#icon-expertise-tig-quality-mask)"
      />
    </svg>
  );
}

/** Защитный газ — два баллона (исходный рисунок, цвет как .card:hover border) */
export function IconCompetencyGas({ className, title, ...p }: IconProps) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox="0 0 24 24"
      fill="none"
      className={['inline-block shrink-0', className].filter(Boolean).join(' ')}
      aria-hidden={title ? undefined : true}
      role={title ? 'img' : undefined}
      {...p}
      style={{ color: 'var(--accent-orange)' }}
    >
      {title ? <title>{title}</title> : null}
      <defs>
        <mask
          id="icon-expertise-shielding-gases-mask"
          maskUnits="userSpaceOnUse"
          x="0"
          y="0"
          width="24"
          height="24"
          style={{ maskType: 'alpha' }}
        >
          <image
            href="/images/icons/shielding-gases.png"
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
        mask="url(#icon-expertise-shielding-gases-mask)"
      />
    </svg>
  );
}

/** Техника безопасности с газами (исходный рисунок, цвет как .card:hover border) */
export function IconCompetencyGasSafety({ className, title, ...p }: IconProps) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox="0 0 24 24"
      fill="none"
      className={['inline-block shrink-0', className].filter(Boolean).join(' ')}
      aria-hidden={title ? undefined : true}
      role={title ? 'img' : undefined}
      {...p}
      style={{ color: 'var(--accent-orange)' }}
    >
      {title ? <title>{title}</title> : null}
      <defs>
        <mask
          id="icon-expertise-gas-safety-mask"
          maskUnits="userSpaceOnUse"
          x="0"
          y="0"
          width="24"
          height="24"
          style={{ maskType: 'alpha' }}
        >
          <image
            href="/images/icons/gas-safety.png"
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
        mask="url(#icon-expertise-gas-safety-mask)"
      />
    </svg>
  );
}

/** Газы для резки (исходный рисунок, цвет как .card:hover border) */
export function IconCompetencyCutting({ className, title, ...p }: IconProps) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox="0 0 24 24"
      fill="none"
      className={['inline-block shrink-0', className].filter(Boolean).join(' ')}
      aria-hidden={title ? undefined : true}
      role={title ? 'img' : undefined}
      {...p}
      style={{ color: 'var(--accent-orange)' }}
    >
      {title ? <title>{title}</title> : null}
      <defs>
        <mask
          id="icon-expertise-cutting-gases-mask"
          maskUnits="userSpaceOnUse"
          x="0"
          y="0"
          width="24"
          height="24"
          style={{ maskType: 'alpha' }}
        >
          <image
            href="/images/icons/cutting-gases.png"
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
        mask="url(#icon-expertise-cutting-gases-mask)"
      />
    </svg>
  );
}

/** Металлургия сварных соединений (высота рисунка 50%, цвет как бренд) */
export function IconCompetencyMetallurgy({
  className,
  title,
  ...p
}: IconProps) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox="0 0 24 24"
      fill="none"
      className={['inline-block shrink-0', className].filter(Boolean).join(' ')}
      aria-hidden={title ? undefined : true}
      role={title ? 'img' : undefined}
      {...p}
      style={{ color: 'var(--accent-orange)', width: '2.25rem' }}
    >
      {title ? <title>{title}</title> : null}
      <defs>
        <mask
          id="icon-expertise-weld-metallurgy-mask"
          maskUnits="userSpaceOnUse"
          x="0"
          y="0"
          width="24"
          height="24"
          style={{ maskType: 'alpha' }}
        >
          <image
            href="/images/icons/weld-metallurgy.png"
            width="24"
            height="24"
            preserveAspectRatio="xMidYMid meet"
          />
        </mask>
      </defs>
      <g transform="translate(0 3) scale(1 0.75)">
        <rect
          width="24"
          height="24"
          fill="currentColor"
          mask="url(#icon-expertise-weld-metallurgy-mask)"
        />
      </g>
    </svg>
  );
}
