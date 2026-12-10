'use client';

import { useLayoutEffect, useState, type PropsWithChildren } from 'react';
import { ThemeContext } from './theme-context';
import { readTheme, resolveTheme, THEME_STORAGE_KEY, type Theme } from '@/shared/utils/theme';

export function ThemeProvider({ children }: PropsWithChildren) {
  const [theme, updateTheme] = useState<Theme>('system');

  useLayoutEffect(() => {
    updateTheme(readTheme());
  }, []);

  const setTheme = (value: Theme) => {
    updateTheme(value);
    try {
      window.localStorage.setItem(THEME_STORAGE_KEY, value);
    } catch {
      // The preference still works when browser storage is unavailable.
    }
  };

  useLayoutEffect(() => {
    const media = window.matchMedia('(prefers-color-scheme: dark)');
    const apply = () => {
      const resolved = resolveTheme(theme, media.matches);
      document.documentElement.classList.toggle('dark', resolved === 'dark');
      document.documentElement.style.colorScheme = resolved;
    };
    apply();
    if (theme === 'system') media.addEventListener('change', apply);
    return () => media.removeEventListener('change', apply);
  }, [theme]);

  return <ThemeContext.Provider value={{ theme, setTheme }}>{children}</ThemeContext.Provider>;
}
