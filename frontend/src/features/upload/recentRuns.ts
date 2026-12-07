export interface RecentRunItem {
  task_id: string;
  filename: string;
  created_at: string;
}

const STORAGE_KEY = 'novelty.recent_runs.v1';

export function loadRecentRuns(): RecentRunItem[] {
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY);
    if (!raw) return [];
    const parsed = JSON.parse(raw);
    if (!Array.isArray(parsed)) return [];
    return parsed.filter(
      (item): item is RecentRunItem =>
        Boolean(item && typeof item.task_id === 'string' && typeof item.filename === 'string')
    );
  } catch {
    return [];
  }
}

export function saveRecentRun(item: RecentRunItem): void {
  try {
    const current = loadRecentRuns().filter(entry => entry.task_id !== item.task_id);
    const next = [item, ...current].slice(0, 5);
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(next));
  } catch {
    // Ignore storage quota or privacy-mode errors.
  }
}
