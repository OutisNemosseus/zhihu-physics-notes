async function loadStudyEditors() {
  const base = new URL('../../../assets/python-editor/', document.baseURI);
  const response = await fetch(new URL('manifest.json', base));
  if (!response.ok) throw new Error('Editor manifest unavailable');
  const manifest = await response.json();
  const entry = manifest['study-editors.js'];
  const styles = new Set();
  function collect(chunk) {
    for (const css of chunk.css || []) styles.add(css);
    for (const key of chunk.imports || []) collect(manifest[key]);
  }
  collect(entry);
  await Promise.all([...styles].map(file => new Promise((resolve, reject) => {
    const link = document.createElement('link');
    link.rel = 'stylesheet';
    link.href = new URL(file, base);
    link.onload = resolve;
    link.onerror = reject;
    document.head.append(link);
  })));
  await import(new URL(entry.file, base));
}
loadStudyEditors().catch(console.error);

