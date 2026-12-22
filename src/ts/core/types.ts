export type Need = "energy" | "hunger" | "mood";
export interface PlayerState {
  position: { x: number; z: number };
  money: number;
  needs: Record<Need, number>;
  minutes: number;
  employed: boolean;
}
export interface SaveStore {
  load(): Promise<PlayerState | null>;
  save(state: PlayerState): Promise<void>;
}
export const INITIAL_STATE: PlayerState = {
  position: { x: 0, z: 12 }, money: 2500,
  needs: { energy: 84, hunger: 76, mood: 90 },
  minutes: 480, employed: false
};