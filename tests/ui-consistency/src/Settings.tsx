export function Settings() {
  return (
    <main className="bg-white dark:bg-slate-900">
      <section className="rounded border bg-white dark:bg-slate-800">
        <button className="inline-flex items-center rounded-md bg-blue-600 px-4 py-2 text-sm font-medium text-white dark:bg-blue-500 dark:text-white">Save</button>
        <span className="inline-block max-w-full truncate text-xs text-slate-600 dark:text-slate-300">Name</span>
        <span className="inline-block max-w-full truncate text-xs text-slate-600 dark:text-slate-300">Email</span>
      </section>
      <aside role="alert" className="bg-red-50 dark:bg-red-950">Unable to save</aside>
    </main>
  );
}
