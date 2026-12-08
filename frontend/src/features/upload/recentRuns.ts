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
        Boolean(item && typeof item.task_id === 'string' && typeof item.filename === 'string' && typeof item.created_at === 'string')
    );
  } catch {
    return [];
  }
}

export function saveRecentRun(item: RecentRunItem): RecentRunItem[] {
  const next = [item, ...loadRecentRuns().filter(entry => entry.task_id !== item.task_id)].slice(0, 5);
  try {
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(next));
  } catch {
    // Ignore storage quota or privacy-mode errors.
  }
  return next;
}

export function removeRecentRun(taskId: string): RecentRunItem[] {
  const next = loadRecentRuns().filter(entry => entry.task_id !== taskId);
  try {
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(next));
  } catch {
    // Ignore storage quota or privacy-mode errors.
  }
  return next;
}
