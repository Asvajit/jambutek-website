// Runs in Cloudflare's build before deploy: copies each release cover onto the site.
// Never fails the build: a cover that can't be fetched falls back in the page to its remote URL.
import { readFile, writeFile, mkdir, access } from 'node:fs/promises';
const out = 'public/img/covers';
try {
  const list = JSON.parse(await readFile('tools/covers.json', 'utf8'));
  await mkdir(out, { recursive: true });
  let ok = 0, skip = 0, bad = 0;
  const one = async ({ id, url }) => {
    const file = `${out}/${id}.jpg`;
    try { await access(file); skip++; return; } catch {}
    try {
      const r = await fetch(url, { headers: { 'user-agent': 'Mozilla/5.0 (jambutek.com build)' } });
      if (!r.ok || !(r.headers.get('content-type') || '').startsWith('image/')) throw new Error('HTTP ' + r.status);
      const buf = Buffer.from(await r.arrayBuffer());
      if (buf.length < 2000) throw new Error('too small');
      await writeFile(file, buf); ok++;
    } catch (e) { bad++; console.log('cover failed', id, String(e.message || e)); }
  };
  for (let i = 0; i < list.length; i += 6) await Promise.all(list.slice(i, i + 6).map(one));
  console.log(`covers: ${ok} fetched, ${skip} already there, ${bad} failed`);
} catch (e) { console.log('covers step skipped:', String(e.message || e)); }
