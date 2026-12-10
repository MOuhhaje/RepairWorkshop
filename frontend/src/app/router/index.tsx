import { Route, Routes, Link } from 'react-router-dom';
import { FoundationPage } from './foundation-page';

function UnavailablePage() {
  return (
    <main className="mx-auto max-w-xl space-y-4 p-6">
      <h1 className="text-2xl font-semibold">Page indisponible</h1>
      <p>Les routes métier ne sont pas encore implémentées.</p>
      <Link to="/" className="font-medium text-primary underline">
        Retour au socle technique
      </Link>
    </main>
  );
}

export function AppRouter() {
  return (
    <Routes>
      <Route path="/" element={<FoundationPage />} />
      <Route path="*" element={<UnavailablePage />} />
    </Routes>
  );
}
