'use client';

import { useTheme } from '@/app/providers/theme-context';
import { Button } from '@/shared/components/ui/button';
import type { Theme } from '@/shared/utils/theme';

const themes: Array<{ value: Theme; label: string }> = [
  { value: 'light', label: 'Clair' },
  { value: 'dark', label: 'Sombre' },
  { value: 'system', label: 'Système' },
];

export function FoundationPage() {
  const { theme, setTheme } = useTheme();

  return (
    <main className="mx-auto flex min-h-screen max-w-3xl flex-col justify-center gap-6 p-6">
      <header className="flex items-center gap-3">
        <img src="/logo-symbol.svg" alt="" width={48} height={48} />
        <div>
          <p className="text-2xl font-bold">
            Repair<span className="text-primary">Flow</span>
          </p>
          <p className="text-sm text-muted-foreground">Repair smarter. Work better.</p>
        </div>
      </header>
      <section className="space-y-5 rounded-lg border border-border bg-card p-6 text-card-foreground">
        <h1 className="text-2xl font-semibold">Socle technique</h1>
        <p className="text-sm text-muted-foreground">
          Préparation frontend. Aucun module métier ni authentification n'est disponible. Socle
          Next.js App Router, en cours de validation avec Docker.
        </p>
        <fieldset className="space-y-2">
          <legend className="text-sm font-medium">Thème</legend>
          <div className="flex flex-wrap gap-2">
            {themes.map(({ value, label }) => (
              <Button
                key={value}
                aria-pressed={theme === value}
                className={
                  theme === value ? undefined : 'border border-input bg-card text-card-foreground'
                }
                onClick={() => setTheme(value)}
              >
                {label}
              </Button>
            ))}
          </div>
        </fieldset>
      </section>
    </main>
  );
}
