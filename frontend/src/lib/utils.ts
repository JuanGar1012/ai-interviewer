import { clsx } from "clsx";

export function cn(...values: Array<string | undefined | false | null>) {
  return clsx(values);
}

export function formatTrack(track: string) {
  return track.replaceAll("_", " ").replace(/\b\w/g, (char) => char.toUpperCase());
}

export function scoreTone(score?: number | null) {
  if (score == null) return "text-slate-500";
  if (score >= 8) return "text-signal";
  if (score >= 6) return "text-amber-600";
  return "text-rose-600";
}

