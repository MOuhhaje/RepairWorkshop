import { useLayoutEffect, useState, type PropsWithChildren } from 'react';
import { ThemeContext } from './theme-context';
import { readTheme, resolveTheme, THEME_STORAGE_KEY, type Theme } from '@/shared/utils/theme';

export function ThemeProvider({ children }: PropsWithChildren) {
  const [theme, setTheme] = useState<Theme>(readTheme);

  useLayoutEffect(() => {
    const media = window.matchMedia('(prefers-color-scheme: dark)');
    const apply = () => {
      const resolved = resolveTheme(theme, media.matches);
      document.documentElement.classList.toggle('dark', resolved === 'dark');
      document.documentElement.style.colorScheme = resolved;
    };
    apply();
    if (theme === 'system') media.addEventListener('change', apply);
    try {
      window.localStorage.setItem(THEME_STORAGE_KEY, theme);
    } catch {
      // The current theme works even when browser storage is unavailable.
    }
    return () => media.removeEventListener('change', apply);
  }, [theme]);

  return <ThemeContext.Provider value={{ theme, setTheme }}>{children}</ThemeContext.Provider>;
}
