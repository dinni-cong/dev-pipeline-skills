// Baseline for plain JavaScript modules. Keep the project's JSX/TS parser settings.
export default [
  {
    files: ['**/*.js', '**/*.mjs'],
    rules: {
      'eqeqeq': ['error', 'always'],
      'no-const-assign': 'error',
      'no-duplicate-case': 'error',
      'no-fallthrough': 'error',
      'no-unreachable': 'error',
      'no-unused-vars': ['error', { args: 'after-used' }],
    },
  },
];
