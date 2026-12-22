export function formatGameTime(minutes: number): string {
  const m = ((Math.floor(minutes) % 1440) + 1440) % 1440;
  return `${String(Math.floor(m / 60)).padStart(2,"0")}:${String(m % 60).padStart(2,"0")}`;
}
export function advanceTime(minutes: number, deltaSeconds: number): number {
  return minutes + deltaSeconds * 1.4;
}