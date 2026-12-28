// What makes one episode different from another. episodeRoot() fills this in from episode.json.
export type Rig = Record<string, { w: number; h: number; head?: number[]; arm?: number[] }>;
export type EpisodeJson = { id: string; slug: string; end: number; speed: number; look?: string };
type Cfg = EpisodeJson & { sets: string; puppets: string; rig: Rig };
let current: Cfg | null = null;
export const configure = (e: EpisodeJson, rig: Rig = {}) => { current = { ...e, sets: `${e.id}/bw`, puppets: `${e.id}/puppets`, rig }; };
export const cfg = (): Cfg => { if (!current) throw new Error("Call episodeRoot() first (see episodes/_template/Episode.tsx)"); return current; };
