// Search, the options of a command, Copy, and the contents on a phone. The pages read well without it.
const version = document.querySelector('script[src*="docs.js"]').src.split('?')[1];
let index;
const load = () => index ||= fetch('/search.json?' + version).then(r => r.json()).catch(() => { index = null; return []; });

for (const input of document.querySelectorAll('.find input')) {
	const box = input.nextElementSibling;
	const show = async () => {
		const q = input.value.toLowerCase().trim(), words = q.split(/\s+/).filter(Boolean);
		if (!words.length) { box.hidden = true; return; }
		const all = await load();
		if (input.value.toLowerCase().trim() !== q) return; // typed on meanwhile
		const score = t => { t = t.toLowerCase(); return t === q ? 0 : t.startsWith(q) ? 1 : t.includes(q) ? 2 : 3; };
		const hits = all.filter(f => { const s = (f[0] + ' ' + f[1] + ' ' + f[3]).toLowerCase(); return words.every(w => s.includes(w)); })
			.map((f, i) => [score(f[0]), i, f]).sort((a, b) => a[0] - b[0] || a[1] - b[1]).slice(0, 10);
		box.replaceChildren(...hits.map(([, , f]) => {
			const a = document.createElement('a'), t = document.createElement('span'), w = document.createElement('small');
			a.href = f[2]; t.textContent = f[0]; w.textContent = f[1]; a.append(t, w);
			return a;
		}));
		if (!hits.length) { const p = document.createElement('p'); p.textContent = 'Nothing found. Try another word.'; box.append(p); }
		box.hidden = false;
	};
	input.addEventListener('focus', () => { load(); show(); });
	input.addEventListener('input', show);
	input.parentNode.addEventListener('keydown', e => {
		const list = [...box.querySelectorAll('a')], at = list.indexOf(document.activeElement);
		if (e.key === 'Escape') { box.hidden = true; }
		if (e.key === 'Enter' && e.target === input && list[0] && !box.hidden) list[0].click();
		if (e.key === 'ArrowDown' && list.length) { e.preventDefault(); list[Math.min(at + 1, list.length - 1)].focus(); }
		if (e.key === 'ArrowUp' && at >= 0) { e.preventDefault(); (list[at - 1] || input).focus(); }
	});
	document.addEventListener('click', e => { if (!input.parentNode.contains(e.target)) box.hidden = true; });
}

for (const b of document.querySelectorAll('.chips button')) b.addEventListener('click', () => {
	const on = b.getAttribute('aria-pressed') !== 'true';
	b.setAttribute('aria-pressed', on);
	document.querySelector(`.line [data-i="${b.dataset.o}"]`).hidden = !on;
});

document.querySelector('.line .copy')?.addEventListener('click', async e => {
	const b = e.currentTarget, t = document.querySelector('.line .t').cloneNode(true);
	t.querySelectorAll('[hidden]').forEach(x => x.remove());
	try { await navigator.clipboard.writeText(t.textContent.trim()); b.textContent = 'Copied'; } catch { b.textContent = 'Not copied'; }
	setTimeout(() => { b.textContent = 'Copy'; }, 1400);
});

// The page you are on, in view in a long list.
for (const on of document.querySelectorAll('.col .on')) {
	const c = on.closest('.col'), y = on.offsetTop;
	if (y + 60 > c.clientHeight) c.scrollTop = y - c.clientHeight / 2;
}

document.querySelector('.menu')?.addEventListener('click', e => {
	e.currentTarget.setAttribute('aria-expanded', document.body.classList.toggle('open'));
});
