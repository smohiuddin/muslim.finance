import { NavLink, useLocation } from "react-router-dom";
import { planModules } from "../data/modules";

const modulePaths = planModules.map((m) => m.href);

export function Sidebar({
  sub,
}: {
  sub?: { label: string; to?: string; active?: boolean; ring?: "done" | "mid" | "low" | "" }[];
}) {
  const { pathname } = useLocation();
  const onModule = modulePaths.some((p) => pathname === p || pathname.startsWith(`${p}/`));

  return (
    <aside className="sidebar">
      <a className="brand" href="/">
        muslim.finance
      </a>
      <p className="side-stage">Plan</p>
      <nav className="side-nav">
        <NavLink
          to="/plan"
          end
          className={({ isActive }) => `nav-item${isActive || onModule ? " is-active" : ""}`}
        >
          My Plan
        </NavLink>
        {sub ? (
          <div className="nav-sub">
            {sub.map((item) =>
              item.to ? (
                <NavLink
                  key={item.label}
                  to={item.to}
                  className={({ isActive }) =>
                    `nav-sub-item${isActive || item.active ? " is-active" : ""}`
                  }
                >
                  {item.label} <span className={`mini-ring ${item.ring ?? ""}`} />
                </NavLink>
              ) : (
                <span
                  key={item.label}
                  className={`nav-sub-item${item.active ? " is-active" : ""}`}
                >
                  {item.label} <span className={`mini-ring ${item.ring ?? ""}`} />
                </span>
              )
            )}
          </div>
        ) : null}
        <NavLink
          to="/assets"
          className={({ isActive }) => `nav-item${isActive ? " is-active" : ""}`}
        >
          Assets
        </NavLink>
        <NavLink
          to="/ethics"
          className={({ isActive }) => `nav-item${isActive ? " is-active" : ""}`}
        >
          Ethics
        </NavLink>
        <NavLink
          to="/guides"
          className={({ isActive }) => `nav-item${isActive ? " is-active" : ""}`}
        >
          Guides
        </NavLink>
      </nav>
    </aside>
  );
}
