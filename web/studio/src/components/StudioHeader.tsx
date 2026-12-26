import { colors } from "../theme/colors";

export function StudioHeader() {
  return (
    <header>
      <div className="bar">
        <div className="brand">
          <svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true">
            <rect width="32" height="32" rx="10" fill={colors.brand} />
            <path d="M8 8 24 16 8 24 12 16Z" fill={colors.surface} />
            <circle cx="9" cy="16" r="2" fill={colors.accent} />
          </svg>
          Media Pilot
        </div>
        <span className="local">Local studio</span>
      </div>
    </header>
  );
}
