export default function RootNotFound() {
  return (
    <main className="container-wide px-4 py-16">
      <p className="eyebrow-blue mb-3">404</p>
      <h1 className="heading-1 mb-4 text-accent-orange">Page not found</h1>
      <p className="lead mb-8 max-w-2xl">
        The page you requested does not exist or has been moved.
      </p>
      <p className="flex flex-wrap gap-3">
        <a href="/en" className="btn-primary">
          English
        </a>
        <a href="/ru" className="btn-secondary">
          Русский
        </a>
        <a href="/lv" className="btn-secondary">
          Latviešu
        </a>
      </p>
    </main>
  );
}
