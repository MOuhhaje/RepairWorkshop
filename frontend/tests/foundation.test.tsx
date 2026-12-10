import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import { FoundationPage } from '@/app/foundation-page';
import NotFound from '@/app/not-found';
import { ThemeProvider } from '@/app/providers/theme-provider';
import { parseTheme, resolveTheme, THEME_STORAGE_KEY } from '@/shared/utils/theme';
import { makeStore } from '@/app/store';
import { apiClient } from '@/shared/api/client';

function renderPage() {
  return render(
    <ThemeProvider>
      <FoundationPage />
    </ThemeProvider>,
  );
}

describe('Frontend foundation', () => {
  it('renders the technical landing without a business module', () => {
    renderPage();
    expect(screen.getByRole('heading', { name: 'Socle technique' })).toBeInTheDocument();
  });

  it('uses a non-business fallback for unavailable routes', () => {
    render(<NotFound />);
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
    const first = makeStore();
    const second = makeStore();
    expect(first).not.toBe(second);
    expect(first.getState()).not.toBe(second.getState());
    expect(first.getState()).toEqual({});
    expect(apiClient.defaults.baseURL).toBe('/');
    expect(apiClient.defaults.withCredentials).toBe(true);
    expect(apiClient.defaults.allowAbsoluteUrls).toBe(false);
  });
});
