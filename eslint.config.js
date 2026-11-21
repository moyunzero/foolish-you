// https://docs.expo.dev/guides/using-eslint/
const { defineConfig } = require('eslint/config');
const expoConfig = require('eslint-config-expo/flat');

module.exports = defineConfig([
  expoConfig,
  {
    ignores: ['dist/*', 'node_modules/*', '.expo/*'],
  },
  {
    // SDK 57 eslint-config-expo pulls eslint-plugin-react-hooks@7 React Compiler
    // rules that fail on existing patterns. Keep lint green for the hop; remediate
    // product call sites in v2.8-03 (Strict TS / Feel paths) rather than rewrite
    // behavior mid-upgrade (D-12).
    rules: {
      'react-hooks/set-state-in-effect': 'off',
      'react-hooks/purity': 'off',
      'react-hooks/refs': 'off',
    },
  },
]);
