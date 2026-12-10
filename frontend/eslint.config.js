import js from '@eslint/js';
import globals from 'globals';
import reactHooks from 'eslint-plugin-react-hooks';
import tseslint from 'typescript-eslint';

export default [
  {
    ignores: [
      '.next/**',
      'out/**',
      'dist/**',
      'coverage/**',
      'node_modules/**',
      'next-env.d.ts',
      // Generator-owned output is checked for drift and still typechecked.
      'src/shared/api/generated/openapi.ts',
    ],
  },
  js.configs.recommended,
  ...tseslint.configs.recommended,
  {
    files: ['src/**/*.{ts,tsx}', 'tests/**/*.{ts,tsx}'],
    languageOptions: { globals: globals.browser },
    plugins: { 'react-hooks': reactHooks },
    rules: {
      'react-hooks/rules-of-hooks': 'error',
      'react-hooks/exhaustive-deps': 'error',
    },
  },
  {
    files: ['src/shared/**/*.{ts,tsx}'],
    rules: {
      'no-restricted-imports': [
        'error',
        {
          patterns: [
            {
              group: ['@/app/**', '@/features/**', '**/app/**', '**/features/**'],
              message: 'shared must not depend on app or features',
            },
          ],
        },
      ],
    },
  },
  {
    files: ['next.config.ts', 'vitest.config.ts', 'postcss.config.mjs', 'eslint.config.js'],
    languageOptions: { globals: globals.node },
  },
];
