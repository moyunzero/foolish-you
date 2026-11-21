import { runAfterInteractions } from '../../../lib/platform/runAfterInteractions';

describe('runAfterInteractions', () => {
  const originalRic = globalThis.requestIdleCallback;
  const originalCancel = globalThis.cancelIdleCallback;

  afterEach(() => {
    if (originalRic === undefined) {
      delete (globalThis as { requestIdleCallback?: unknown }).requestIdleCallback;
    } else {
      globalThis.requestIdleCallback = originalRic;
    }
    if (originalCancel === undefined) {
      delete (globalThis as { cancelIdleCallback?: unknown }).cancelIdleCallback;
    } else {
      globalThis.cancelIdleCallback = originalCancel;
    }
  });

  it('resolves callback result via requestIdleCallback when available', async () => {
    const scheduled: IdleRequestCallback[] = [];
    globalThis.requestIdleCallback = ((cb: IdleRequestCallback) => {
      scheduled.push(cb);
      return 1;
    }) as typeof globalThis.requestIdleCallback;
    globalThis.cancelIdleCallback = jest.fn() as typeof globalThis.cancelIdleCallback;

    const pending = runAfterInteractions(() => 42);
    expect(scheduled).toHaveLength(1);
    scheduled[0]!({
      didTimeout: false,
      timeRemaining: () => 10,
    } as IdleDeadline);

    await expect(pending).resolves.toBe(42);
  });

  it('falls back to setTimeout when requestIdleCallback is missing', async () => {
    delete (globalThis as { requestIdleCallback?: unknown }).requestIdleCallback;
    jest.useFakeTimers();

    const pending = runAfterInteractions(async () => 'ok');
    jest.runAllTimers();
    await expect(pending).resolves.toBe('ok');

    jest.useRealTimers();
  });

  it('does not import the legacy interaction queue API', () => {
    // eslint-disable-next-line @typescript-eslint/no-require-imports
    const src = require('fs').readFileSync(
      require('path').join(__dirname, '../../../lib/platform/runAfterInteractions.ts'),
      'utf8',
    ) as string;
    expect(src).not.toMatch(/from ['"]react-native['"]/);
    expect(src).toMatch(/requestIdleCallback/);
  });
});

