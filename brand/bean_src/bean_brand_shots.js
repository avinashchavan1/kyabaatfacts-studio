const KB_SAFE = true; const KB_MOTION = false;
const Y = '#FFC83D', INK = '#14123A', PUNCH = '#FF4B3E';
VOX.reel({ stations: [() => {}], tag: () => {} }); subtitle = function () {};
function dots(c, w, h, col) { c.fillStyle = col; for (let y = 10; y < h; y += 34) for (let x = (y / 34) % 2 ? 27 : 10; x < w; x += 34) { c.beginPath(); c.arc(x, y, 3, 0, 6.283); c.fill(); } }
function word(c, txt, x, y, size, col, font = 'Montserrat', weight = 900) { c.font = `${weight} ${size}px ${font}`; c.fillStyle = col; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(txt, x, y); }
const MODE = (typeof FRAME_MODE !== 'undefined') ? FRAME_MODE : null;
function avatarA(c) {   // Bean on ink, yellow dots — reads at tiny circle size
  c.fillStyle = INK; c.fillRect(0, 0, 1080, 1080); dots(c, 1080, 1080, 'rgba(255,200,61,0.10)');
  VOX.buddy(c, 540, 600, 2.6, 1, { pose: 'wave', at: -1, look: [700, 700], seed: 2 });
}
function avatarB(c) {   // Bean on brand yellow with a cream paper disc behind it
  c.fillStyle = Y; c.fillRect(0, 0, 1080, 1080); dots(c, 1080, 1080, 'rgba(20,18,58,0.10)');
  c.save(); VOX.shadow(c, 1.2); c.fillStyle = '#FBF6EA'; c.beginPath(); c.arc(540, 560, 400, 0, 6.283); c.fill(); c.restore();
  VOX.buddy(c, 540, 590, 2.4, 1, { pose: 'idle', at: -1, look: [540, 900], seed: 3 });
}
function banner(c, W_, H_) {   // 1920x1080 (exported at 2560x1440); safe area = centre 1160 x 317
  c.fillStyle = Y; c.fillRect(0, 0, W_, H_); dots(c, W_, H_, 'rgba(20,18,58,0.10)');
  const cx = W_ / 2, cy = H_ / 2;
  // Bean waving on the left edge of the safe area, a second Bean peeking from the bottom-right corner (desktop only)
  c.save(); VOX.shadow(c, 1); c.fillStyle = '#FBF6EA'; c.beginPath(); c.arc(cx - 400, cy, 140, 0, 6.283); c.fill(); c.restore();
  VOX.buddy(c, cx - 400, cy + 12, 0.82, 1, { pose: 'wave', at: -1, look: [cx, cy], seed: 1 });
  word(c, 'Har fact pe bologe:', cx + 130, cy - 112, 46, INK, 'Montserrat', 800);
  word(c, 'KYA BAAT!', cx + 130, cy - 32, 124, INK);
  c.save(); c.fillStyle = INK; const pw = 800, ph = 50; c.beginPath(); c.roundRect(cx + 130 - pw / 2, cy + 44, pw, ph, 26); c.fill(); c.restore();
  word(c, 'Science · History · Animals · Space · Money & more', cx + 130, cy + 70, 25, Y, 'Montserrat', 800);
  word(c, 'New facts every week · Hindi + English', cx + 130, cy + 122, 28, INK, 'Montserrat', 700);
  VOX.buddy(c, W_ - 170, H_ - 40, 1.1, 1, { pose: 'peek', at: -5, look: [cx, cy], seed: 5 });
  VOX.buddy(c, 170, 140, 0.8, 1, { pose: 'shock', at: -5, look: [cx, cy], seed: 7 });
}
const SHOTS = new Proxy({}, { get: () => (ctx, u, p, sh, t, post) => { post.noLogo = true; post.ui = c => {
  if (window.BRAND === 'avatarA') avatarA(c); else if (window.BRAND === 'avatarB') avatarB(c); else banner(c, W, H); }; } });
function buildScenes() { return VOX.load(); }
