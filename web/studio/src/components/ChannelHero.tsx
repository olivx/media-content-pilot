import type { ReactNode } from "react";
import { colors } from "../theme/colors";

type ChannelHeroProps = {
  eyebrow: string;
  title: string;
  description: string;
  children?: ReactNode;
};

export function ChannelHero({
  eyebrow,
  title,
  description,
  children,
}: ChannelHeroProps) {
  return (
    <div className="hero">
      <div>
        <small>{eyebrow}</small>
        <h1>{title}</h1>
        <p>{description}</p>
        {children}
      </div>
      <Artwork />
    </div>
  );
}

function Artwork() {
  return (
    <svg className="art" viewBox="0 0 360 200" aria-hidden="true">
      <circle cx="212" cy="105" r="81" fill={colors.sun} />
      <path fill={colors.sunlight} d="M143 63a81 81 0 0 1 138 0z" />
      <path
        d="M0 190 144 96 218 148 308 78 360 116V200H0"
        fill={colors.ridge}
      />
      <path d="m34 200 141-76 67 43 90-51 28 18v66" fill={colors.hill} />
      <path d="m131 200 127-58 44 19 58-25v64" fill={colors.foreground} />
      <g fill="none" stroke={colors.surface} opacity=".8">
        <ellipse
          cx="210"
          cy="94"
          rx="147"
          ry="27"
          transform="rotate(-23 210 94)"
        />
        <path d="M109 35v20m-10-10h20m188-11v14m-7-7h14" />
      </g>
      <circle cx="100" cy="158" r="5" fill={colors.surface} />
    </svg>
  );
}
