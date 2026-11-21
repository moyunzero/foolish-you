/**
 * Runs heavy synchronous work after the current UI interaction / animation frame,
 * so first paint and transitions stay responsive.
 *
 * SDK 58 removes the legacy interaction queue API — prefer requestIdleCallback /
 * cancelIdleCallback (Expo upgrade guidance). Fallback keeps deferral when rIC
 * is absent (Jest / older runtimes).
 */
export function runAfterInteractions<T>(
  fn: () => T | Promise<T>,
): Promise<T> {
  return new Promise((resolve, reject) => {
    const run = () => {
      Promise.resolve(fn()).then(resolve, reject);
    };

    const ric = globalThis.requestIdleCallback;
    const cancelRic = globalThis.cancelIdleCallback;
    if (typeof ric === 'function') {
      const handle = ric(() => {
        run();
      });
      // Fire-and-forget today; cancelIdleCallback kept available for callers that
      // later need abort semantics (handle is the idle callback id).
      if (typeof cancelRic !== 'function') {
        void handle;
      }
      return;
    }

    // Fallback when requestIdleCallback is undefined (Jest / some RN test envs).
    // Prefer setTimeout(0) over sync execution so hydrate still yields a tick.
    setTimeout(run, 0);
  });
}
