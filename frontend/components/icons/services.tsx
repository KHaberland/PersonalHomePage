import type { SVGProps } from 'react';

type IconProps = SVGProps<SVGSVGElement> & { title?: string };

const base = 'inline-block shrink-0 text-current';

/** Консультации — диалог, документ */
export function IconServiceConsulting({ className, title, ...p }: IconProps) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.5"
      strokeLinecap="round"
      strokeLinejoin="round"
      className={className ?? base}
      aria-hidden={title ? undefined : true}
      role={title ? 'img' : undefined}
      {...p}
    >
      {title ? <title>{title}</title> : null}
      <path d="M8 9h8M8 13h5" />
      <path d="M6 4h12a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-4l-4 3v-3H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z" />
    </svg>
  );
}

/** Повышение качества сварки — лупа с галочкой над швом */
export function IconServiceTigTorch({ className, title, ...p }: IconProps) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.5"
      strokeLinecap="round"
      strokeLinejoin="round"
      className={className ?? base}
      aria-hidden={title ? undefined : true}
      role={title ? 'img' : undefined}
      {...p}
    >
      {title ? <title>{title}</title> : null}
      <circle cx="10.5" cy="9.5" r="6" />
      <path d="M15 14.2 20.5 20" />
      <path d="M7.6 9.6 9.7 11.7 13.6 7.5" />
      <path d="M3 20h11" />
    </svg>
  );
}

/** Оптимизация процесса — газовый редуктор (исходный рисунок, цвет currentColor) */
export function IconServiceImplementation({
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
          id="icon-welding-regulator-mask"
          maskUnits="userSpaceOnUse"
          x="0"
          y="0"
          width="24"
          height="24"
          style={{ maskType: 'alpha' }}
        >
          <image
            href="/images/icons/welding-regulator.png"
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
        mask="url(#icon-welding-regulator-mask)"
      />
    </svg>
  );
}

/** Подбор оборудования — инструмент и блок */
export function IconServiceEquipment({ className, title, ...p }: IconProps) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.5"
      strokeLinecap="round"
      strokeLinejoin="round"
      className={className ?? base}
      aria-hidden={title ? undefined : true}
      role={title ? 'img' : undefined}
      {...p}
    >
      {title ? <title>{title}</title> : null}
      <path d="M14.5 4L19 8.5l-7 7L5 8.5 9.5 4h5z" />
      <path d="M9 14l-4 4M11 16l-2 2" />
      <path d="M12 11h.01" />
    </svg>
  );
}

/** Выбор защитного газа — баллон с редуктором (исходный рисунок, цвет currentColor) */
export function IconServiceGasSelection({ className, title, ...p }: IconProps) {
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
          id="icon-welding-cylinder-mask"
          maskUnits="userSpaceOnUse"
          x="0"
          y="0"
          width="24"
          height="24"
          style={{ maskType: 'alpha' }}
        >
          <image
            href="/images/icons/welding-cylinder.png"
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
        mask="url(#icon-welding-cylinder-mask)"
      />
    </svg>
  );
}

/** Поддержка проектов / WPS — исходный рисунок, цвет currentColor */
export function IconServiceOpenBook({ className, title, ...p }: IconProps) {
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
          id="icon-project-wps-support-mask"
          maskUnits="userSpaceOnUse"
          x="0"
          y="0"
          width="24"
          height="24"
          style={{ maskType: 'alpha' }}
        >
          <image
            href="/images/icons/project-wps-support.png"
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
        mask="url(#icon-project-wps-support-mask)"
      />
    </svg>
  );
}

/** Обучение — шапочка магистра */
export function IconServiceTraining({ className, title, ...p }: IconProps) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.5"
      strokeLinecap="round"
      strokeLinejoin="round"
      className={className ?? base}
      aria-hidden={title ? undefined : true}
      role={title ? 'img' : undefined}
      {...p}
    >
      {title ? <title>{title}</title> : null}
      <path d="M2 10l10-5 10 5-10 5z" />
      <path d="M6 12v5c0 1 2 2 6 2s6-1 6-2v-5" />
      <path d="M20 10v5.5" />
      <circle cx="20" cy="17" r="1" fill="currentColor" stroke="none" />
    </svg>
  );
}
