export function money(n: number) {
  return `$${Math.round(n).toLocaleString("en-US")}`;
}

export function pct(n: number, digits = 1) {
  return `${n.toFixed(digits)}%`;
}
