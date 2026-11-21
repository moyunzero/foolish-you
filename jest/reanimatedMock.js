'use strict';

/**
 * Lightweight Reanimated mock for Jest on SDK 58 / Reanimated 4.7+.
 * Official `react-native-reanimated/mock` pulls real index which throws on
 * `setCSSEventHandler` under JSReanimated — hop-blocking for four-gate.
 */
const React = require('react');
const RN = require('react-native');

const NOOP = () => {};
const ID = (value) => value;
const IMMEDIATE = (fn) => (typeof fn === 'function' ? fn() : fn);

const AnimatedComponent = React.forwardRef((props, ref) =>
  React.createElement(RN.View, { ...props, ref }),
);
AnimatedComponent.displayName = 'Animated.View';

const createAnimatedComponent = (Component) => {
  const Wrapped = React.forwardRef((props, ref) =>
    React.createElement(Component, { ...props, ref }),
  );
  Wrapped.displayName = `Animated(${Component.displayName || Component.name || 'Component'})`;
  return Wrapped;
};

/** Chainable layout/entering builder: FadeIn.delay(900).duration(450) */
const createEntering = () => {
  const api = {};
  const chain = () => api;
  for (const key of [
    'duration',
    'delay',
    'springify',
    'damping',
    'stiffness',
    'mass',
    'withInitialValues',
    'easing',
    'randomDelay',
    'reduceMotion',
  ]) {
    api[key] = chain;
  }
  api.build = () => NOOP;
  return api;
};

const entering = new Proxy(
  {},
  {
    get: (_t, prop) => {
      if (prop === 'build') return () => NOOP;
      // FadeIn.delay(...) — treat property access as starting a chain
      const starter = createEntering();
      if (typeof starter[prop] === 'function') {
        return starter[prop];
      }
      return starter;
    },
    apply: () => createEntering(),
  },
);

module.exports = {
  __esModule: true,
  default: {
    call: NOOP,
    createAnimatedComponent,
    addWhitelistedNativeProps: NOOP,
    View: AnimatedComponent,
    Text: createAnimatedComponent(RN.Text),
    Image: createAnimatedComponent(RN.Image),
    ScrollView: createAnimatedComponent(RN.ScrollView),
    FlatList: createAnimatedComponent(RN.FlatList),
  },
  createAnimatedComponent,
  useSharedValue: (init) => {
    const box = { value: init };
    return {
      get value() {
        return box.value;
      },
      set value(next) {
        box.value = next;
      },
      get: () => box.value,
      set: (next) => {
        box.value = typeof next === 'function' ? next(box.value) : next;
      },
    };
  },
  useAnimatedStyle: IMMEDIATE,
  useAnimatedProps: IMMEDIATE,
  useDerivedValue: (processor) => {
    const result = typeof processor === 'function' ? processor() : processor;
    return { value: result, get: () => result };
  },
  useAnimatedRef: () => ({ current: null }),
  useAnimatedScrollHandler: () => NOOP,
  useAnimatedReaction: NOOP,
  useEvent: () => NOOP,
  useHandler: () => ({
    context: {},
    doDependenciesDiffer: false,
    useWeb: true,
  }),
  useReducedMotion: () => false,
  withTiming: ID,
  withSpring: ID,
  withDelay: (_d, v) => v,
  withSequence: (...args) => args[args.length - 1],
  withRepeat: ID,
  cancelAnimation: NOOP,
  interpolate: ID,
  Extrapolation: { CLAMP: 'clamp', EXTEND: 'extend', IDENTITY: 'identity' },
  Easing: new Proxy(
    {},
    {
      get: () => ID,
    },
  ),
  ReduceMotion: { System: 'system', Always: 'always', Never: 'never' },
  FadeIn: entering,
  FadeInDown: entering,
  FadeOut: entering,
  ZoomIn: entering,
  Layout: entering,
  runOnJS: (fn) => fn,
  runOnUI: (fn) => fn,
  setUpTests: NOOP,
};
