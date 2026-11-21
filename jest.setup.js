global.__DEV__ = true;

jest.mock('@react-native-async-storage/async-storage', () =>
  require('@react-native-async-storage/async-storage/jest/async-storage-mock'),
);

// RNGH 3 (SDK 58): stub native module — Proxy so new methods don't break Jest.
const createRnghNativeStub = () =>
  new Proxy(
    {},
    {
      get: (_t, prop) => {
        if (prop === '__esModule') return true;
        return jest.fn();
      },
    },
  );

jest.mock('react-native-gesture-handler/src/RNGestureHandlerModule', () => ({
  __esModule: true,
  default: createRnghNativeStub(),
}));

jest.mock('react-native-gesture-handler/lib/module/RNGestureHandlerModule', () => ({
  __esModule: true,
  default: createRnghNativeStub(),
}));


// SDK 57+: mock worklets before any reanimated load (native unpackers).
jest.mock('react-native-worklets', () =>
  require('react-native-worklets/lib/module/mock'),
);

// SDK 58 / Reanimated 4.7: official mock pulls real index → setCSSEventHandler throw
// under JSReanimated. Use local lightweight mock (jest/reanimatedMock.js).
jest.mock('react-native-reanimated', () => require('./jest/reanimatedMock'));

jest.mock('expo-notifications', () => ({
  setNotificationHandler: jest.fn(),
  setNotificationChannelAsync: jest.fn(async () => undefined),
  getPermissionsAsync: jest.fn(async () => ({
    granted: false,
    status: 'undetermined',
  })),
  requestPermissionsAsync: jest.fn(async () => ({
    granted: false,
    status: 'denied',
  })),
  scheduleNotificationAsync: jest.fn(async () => 'mock-notification-id'),
  cancelScheduledNotificationAsync: jest.fn(async () => undefined),
  SchedulableTriggerInputTypes: {
    DAILY: 'daily',
    DATE: 'date',
  },
  AndroidImportance: {
    DEFAULT: 3,
  },
}));

jest.mock('@react-native-community/datetimepicker', () => ({
  __esModule: true,
  default: () => null,
}));

jest.mock('react-native-view-shot', () => ({
  captureRef: jest.fn(async () => 'file:///tmp/mock-gallery.png'),
}));

jest.mock('expo-sharing', () => ({
  isAvailableAsync: jest.fn(async () => true),
  shareAsync: jest.fn(async () => undefined),
}));
