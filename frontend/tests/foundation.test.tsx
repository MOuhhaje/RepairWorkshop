import { fireEvent, render, screen } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import { describe, expect, it } from 'vitest';
import { AppRouter } from '@/app/router';
import { ThemeProvider } from '@/app/providers/theme-provider';
import { parseTheme, resolveTheme, THEME_STORAGE_KEY } from '@/shared/utils/theme';
import { store } from '@/app/store';
import { apiClient } from '@/shared/api/client';

function renderPage(path = '/') {
  return render(
    <ThemeProvider>
      <MemoryRouter initialEntries={[path]}>
        <AppRouter />
      </MemoryRouter>
    </ThemeProvider>,
  );
}

describe('Frontend foundation', () => {
  it('renders the technical landing without a business module', () => {
    renderPage();
    expect(screen.getByRole('heading', { name: 'Socle technique' })).toBeInTheDocument();
  });

  it('uses a non-business fallback for unavailable routes', () => {
    renderPage('/app/dashboard');
    expect(screen.getByRole('heading', { name: 'Page indisponible' })).toBeInTheDocument();
  });

  it('selects dark mode and saves only the display preference', () => {
    renderPage();
    fireEvent.click(screen.getByRole('button', { name: 'Sombre' }));
    expect(document.documentElement).toHaveClass('dark');
    expect(window.localStorage.getItem(THEME_STORAGE_KEY)).toBe('dark');
    fireEvent.click(screen.getByRole('button', { name: 'Clair' }));
    expect(document.documentElement).not.toHaveClass('dark');
  });

  it('resolves system preference and rejects unknown stored values', () => {
    expect(resolveTheme('system', true)).toBe('dark');
    expect(resolveTheme('system', false)).toBe('light');
    expect(parseTheme('invalid')).toBe('system');
  });

  it('does not create private Redux state or an external API origin', () => {
    expect(store.getState()).toEqual({});
    expect(apiClient.defaults.baseURL).toBe('/');
    expect(apiClient.defaults.withCredentials).toBe(true);
    expect(apiClient.defaults.allowAbsoluteUrls).toBe(false);
  });
});
