// https://docs.expo.dev/guides/using-eslint/
const { defineConfig } = require('eslint/config');
const expoConfig = require('eslint-config-expo/flat');

module.exports = defineConfig([
  expoConfig,
  {
    ignores: ['dist/*', 'node_modules/*', '.expo/*'],
  },
  {
    // SDK 58 / eslint-plugin-react-hooks@7 Compiler rules: elevated from hop-era
    // `off` to `warn` (D-15). Feel/board call sites remain product-stable; fix or
    // file-scope when touching those paths — do not leave permanently silent.
    rules: {
      'react-hooks/set-state-in-effect': 'warn',
      'react-hooks/purity': 'warn',
      'react-hooks/refs': 'warn',
    },
  },
]);
