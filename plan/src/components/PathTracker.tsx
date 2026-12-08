import { useEffect } from "react";
import { useLocation } from "react-router-dom";
import { usePlan } from "../state/PlanStore";

/** Persist last in-app path for “Continue where I left off”. Close guides on navigate. */
export function PathTracker() {
  const { pathname } = useLocation();
  const { setLastPath, closeGuide } = usePlan();

  useEffect(() => {
    if (pathname && pathname !== "/") {
      setLastPath(pathname);
    }
  }, [pathname, setLastPath]);

  useEffect(() => {
    closeGuide();
    // Close on route change only (not when a guide opens on the same path).
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [pathname]);

  return null;
}
