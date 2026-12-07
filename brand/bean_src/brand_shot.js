// node brand_shot.js <reel dir> <mode> <out.png> [wide]
const { chromium } = require('playwright'); const http = require('http'); const fs = require('fs'); const path = require('path');
const [REEL, MODE, OUT, WIDE] = process.argv.slice(2); const SERIES = path.resolve(REEL, '..', '..'), ENGINE = path.resolve('/home/user/kyabaatfacts-studio/studio/engine');
const LAYERS = [path.join(REEL, 'src'), path.join(SERIES, 'art'), path.join(ENGINE, 'art'), path.join(ENGINE, 'js')], FONTS = [path.join(SERIES, 'fonts'), path.join(ENGINE, 'fonts')];
const resolve = u => { const [, dir, ...rest] = u.split('/'); const name = rest.join('/'); for (const r of dir === 'fonts' ? FONTS : dir === 'x' ? LAYERS : []) { const f = path.join(r, name); if (fs.existsSync(f)) return f; } return null; };
(async () => {
  const srv = http.createServer((q, s) => { const u = decodeURIComponent(q.url.split('?')[0]);
    if (u === '/x/series.js') { s.writeHead(200, { 'Content-Type': 'text/javascript' }); s.end('const SERIES = ' + fs.readFileSync(path.join(SERIES, 'series.json'), 'utf8') + ';\nconst PLATFORM = "instagram";\nconst FRAME = ' + JSON.stringify(WIDE ? 'wide' : 'tall') + ';'); return; }
    const f = resolve(u); if (!f) { s.writeHead(404); s.end(); return; } s.writeHead(200, { 'Content-Type': f.endsWith('.js') ? 'text/javascript' : f.endsWith('.html') ? 'text/html' : 'application/octet-stream' }); s.end(fs.readFileSync(f)); });
  await new Promise(r => srv.listen(0, '127.0.0.1', r));
  const br = await chromium.launch(); const pg = await br.newPage({ viewport: WIDE ? { width: 1920, height: 1080 } : { width: 1080, height: 1920 } });
  pg.on('pageerror', e => console.log('[pageerror]', e.message));
  await pg.goto(`http://127.0.0.1:${srv.address().port}/x/index.html`); await pg.waitForFunction('window.READY===true', null, { timeout: 120000 });
  await pg.evaluate(m => { window.BRAND = m; }, MODE); await pg.evaluate(() => renderFrame(24, 1));
  const png = MODE === 'banner' ? await pg.evaluate(() => { const cv = document.createElement('canvas'); cv.width = 1920; cv.height = 1080; banner(cv.getContext('2d'), 1920, 1080); return cv.toDataURL('image/png'); })
                                : await pg.evaluate(() => document.getElementById('final').toDataURL('image/png')); fs.writeFileSync(OUT, Buffer.from(png.split(',')[1], 'base64'));
  await br.close(); srv.close(); console.log('wrote', OUT);
})();
