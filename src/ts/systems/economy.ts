import type { PlayerState } from "../core/types";
export const ECONOMY = { snackPrice: 120, shiftPay: 850, shiftMinutes: 120 } as const;
export function buySnack(s: PlayerState): PlayerState {
  if (s.money < ECONOMY.snackPrice) return s;
  return { ...s, money: s.money - ECONOMY.snackPrice,
    needs: { ...s.needs, hunger: Math.min(100, s.needs.hunger + 35) },
    minutes: s.minutes + 15 };
}
export function completeShift(s: PlayerState): PlayerState {
  if (!s.employed || s.needs.energy < 15) return s;
  return { ...s, money: s.money + ECONOMY.shiftPay,
    needs: { ...s.needs, energy: s.needs.energy - 18, hunger: Math.max(0, s.needs.hunger - 12) },
    minutes: s.minutes + ECONOMY.shiftMinutes };
}