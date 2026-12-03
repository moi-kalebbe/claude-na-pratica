// Casa em 360: cada cômodo é um panorama transformado em 3D (distância de cada ponto). Arrastar olha, tocar na porta anda até o próximo cômodo.
import * as THREE from 'three';
THREE.ColorManagement.enabled = false;
const q0 = new URLSearchParams(location.search), manual = q0.has('manual'), BASE = './site360/', celular = Math.min(innerWidth, innerHeight) < 600 && !manual;
const Q = (x0, y0, x1, y1) => [x0 / 1000, y0 / 500, x1 / 1000, y1 / 500];   // medidas numa versão de 1000x500
const C = {
  rua: { t: 'A rua', p: 'Pedra, cal e portas verdes.', olhar: .33, saidas: [{ para: 'sala', rot: 'Entrar', q: Q(490.5, 226, 533, 327), folhas: true, som: 'porta' }], amb: 'passaros' },
  sala: { t: 'A sala do piano', p: 'Olha para trás: a rua ficou lá fora.', eu: .972, re: 2.5, saidas: [{ para: 'varanda', rot: 'Ir para a varanda', q: Q(380.5, 179, 459.5, 337) }], amb: 'passaros' },
  varanda: { t: 'A varanda', p: 'Telha, pedra e trepadeira.', eu: .94, re: 2.6, saidas: [{ para: 'piscina', rot: 'Ir para o jardim', q: Q(207, 130, 455, 326), longe: 3.2 }], amb: 'passaros' },
  piscina: { t: 'A piscina', p: 'Experimenta anoitecer.', eu: .06, re: 4, noite: true, saidas: [{ para: 'quarto', rot: 'Subir para o quarto', u: .47, v: .49, longe: 4 }], amb: 'passaros' },
  quarto: { t: 'O quarto', p: 'Duas janelas para as árvores.', eu: .965, re: 2.5, saidas: [{ para: 'rua', rot: 'Começar de novo', u: .965, v: .5, longe: 2 }], amb: 'passaros' },
};
const TAU = Math.PI * 2, $ = i => document.getElementById(i), sv = x => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); }, ent = (a, b, x) => Math.min(1, Math.max(0, (x - a) / (b - a)));
const dirUV = (u, v) => { const lo = (u - .5) * TAU, la = (.5 - v) * Math.PI; return new THREE.Vector3(Math.sin(lo) * Math.cos(la), Math.sin(la), -Math.cos(lo) * Math.cos(la)); };
const rend = new THREE.WebGLRenderer({ antialias: true, powerPreference: 'high-performance' }); rend.autoClear = false; rend.outputColorSpace = THREE.LinearSRGBColorSpace; rend.setPixelRatio(manual ? 2 : Math.min(devicePixelRatio, celular ? 1.75 : 2)); document.body.prepend(rend.domElement);
const ler = u => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error(u)); i.src = BASE + u; });
const tex = i => { const t = new THREE.Texture(i); t.anisotropy = 8; t.wrapS = THREE.RepeatWrapping; t.needsUpdate = true; return t; };
const VS = 'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}';
const FS = `uniform sampler2D foto,foto2,pf;uniform float borda,mist,luz,vao,alfa;uniform vec4 hq;varying vec2 u;
void main(){vec3 c=mix(texture2D(foto,u).rgb,texture2D(foto2,u).rgb,mist);float a=alfa;if(borda>.5){vec2 e=vec2(1./1024.,1./512.)*1.2;float k=texture2D(pf,u).r;float g=max(max(abs(texture2D(pf,u+vec2(e.x,0.)).r-k),abs(texture2D(pf,u-vec2(e.x,0.)).r-k)),max(abs(texture2D(pf,u+vec2(0.,e.y)).r-k),abs(texture2D(pf,u-vec2(0.,e.y)).r-k)));a*=1.-smoothstep(.018,.05,g);}vec2 p=vec2(u.x,1.-u.y);vec2 f=smoothstep(hq.xy-.0008,hq.xy+.0008,p)*(1.-smoothstep(hq.zw-.0008,hq.zw+.0008,p));a*=1.-f.x*f.y*vao;if(a<.004)discard;gl_FragColor=vec4(c*luz,a);}`;
function malha(c, campo, corta) {
  const W = celular ? 384 : 640, H = W / 2, pos = new Float32Array((W + 1) * (H + 1) * 3), uv = new Float32Array((W + 1) * (H + 1) * 2), R = new Float32Array((W + 1) * (H + 1)), idx = [];
  for (let j = 0, k = 0; j <= H; j++) for (let i = 0; i <= W; i++, k++) { const u = i / W, v = j / H, r = 1 / campo(u % 1, v), d = dirUV(u, v); R[k] = r; pos[k * 3] = d.x * r; pos[k * 3 + 1] = d.y * r; pos[k * 3 + 2] = d.z * r; uv[k * 2] = u; uv[k * 2 + 1] = 1 - v; }
  for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) { const a = j * (W + 1) + i, b = a + 1, e = a + W + 1, f = e + 1; if (false) { const h = Math.max(R[a] / R[b], R[b] / R[a], R[e] / R[f], R[f] / R[e]), v = Math.max(R[a] / R[e], R[e] / R[a], R[b] / R[f], R[f] / R[b]); if (h > 1.14 || v > 1.4) continue; } idx.push(a, e, b, b, e, f); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setIndex(idx); return g;
}
async function carregar(n) {
  const c = C[n]; if (c.pronta) return c.pronta; return c.pronta = (async () => {
    const [f, fd, iv, nt, nf] = await Promise.all([ler(n + '.jpg'), ler(n + '-fundo.jpg'), ler(n + '-inv.png'), c.noite ? ler('noite.jpg') : null, c.noite ? ler('noite-fundo.jpg') : null]);
    const cv = document.createElement('canvas'); cv.width = iv.width; cv.height = iv.height; const x = cv.getContext('2d', { willReadFrequently: true, colorSpace: 'srgb' }); x.drawImage(iv, 0, 0); const d = x.getImageData(0, 0, iv.width, iv.height).data, W = iv.width, H = iv.height;
    const le = (k) => (u, v) => { const px = u * W - .5, py = Math.min(H - 1, Math.max(0, v * H - .5)), x0 = Math.floor(px), y0 = Math.floor(py), fx = px - x0, fy = py - y0, g = (X, Y) => { const o = (Math.min(H - 1, Math.max(0, Y)) * W + ((X % W) + W) % W) * 4; const r = k ? d[o + 2] / 255 : (d[o] * 256 + d[o + 1]) / 65535; return r * r * 2.2; }; return Math.max(.02, (g(x0, y0) * (1 - fx) + g(x0 + 1, y0) * fx) * (1 - fy) + (g(x0, y0 + 1) * (1 - fx) + g(x0 + 1, y0 + 1) * fx) * fy); };
    c.tpf = new THREE.Texture(iv); c.tpf.generateMipmaps = false; c.tpf.minFilter = THREE.LinearFilter; c.tpf.wrapS = THREE.RepeatWrapping; c.tpf.needsUpdate = true; c.inv = le(0); c.tf = tex(f); c.cena = new THREE.Scene(); const t2 = nt ? tex(nt) : c.tf, t2f = nf ? tex(nf) : null, tfd = tex(fd);
    const faz = (g, a, b, o) => { const m = new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: FS, transparent: true, side: THREE.FrontSide, uniforms: { pf: { value: c.tpf }, borda: { value: o }, foto: { value: a }, foto2: { value: b || a }, mist: { value: 0 }, luz: { value: 1 }, vao: { value: 0 }, alfa: { value: 1 }, hq: { value: new THREE.Vector4(2, 2, 3, 3) } } }); const e = new THREE.Mesh(g, m); e.frustumCulled = false; e.renderOrder = o; c.cena.add(e); return m; };
    c.mats = [faz(malha(c, le(1), false), tfd, t2f, 0), faz(malha(c, c.inv, true), c.tf, t2, 1)];
    for (const s of c.saidas) { const h = s.q; if (h) { const lado = 1 / c.inv(h[0] - .012, (h[1] + h[3]) / 2), um = (h[0] + h[2]) / 2; s.u = um; s.v = (h[1] + h[3]) / 2; s.d = s.longe || lado * Math.cos((.5 - s.v) * Math.PI); } else s.d = s.longe; s.lon = (s.u - .5) * TAU; s.ponto = dirUV(s.u, .5).multiplyScalar(s.d); s.rotulo = dirUV(s.u, h ? h[1] + (h[3] - h[1]) * .55 : s.v).multiplyScalar(s.d); if (s.folhas) folhas(c, s); }
  })();
}
function folhas(c, s) {
  const [x0, y0, x1, y1] = s.q, xm = (x0 + x1) / 2, n = dirUV(s.u, .5), P = (u, v) => { const d = dirUV(u, v); return d.multiplyScalar(s.d / d.dot(n)); };
  s.f = [[x0, 1], [x1, -1]].map(([h, sg]) => { const p = [P(h, y0), P(h, y1), P(xm, y0), P(xm, y1)], o = p[1].clone(), g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p.flatMap(v => v.clone().sub(o).toArray()), 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute([h, 1 - y0, h, 1 - y1, xm, 1 - y0, xm, 1 - y1], 2)); g.setIndex([0, 1, 2, 1, 3, 2]);
    const m = new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: 'uniform sampler2D foto;uniform float luz;varying vec2 u;void main(){gl_FragColor=vec4(texture2D(foto,u).rgb*luz,1.);}', transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { foto: { value: c.tf }, luz: { value: 1 } } }); const e = new THREE.Mesh(g, m); e.position.copy(o); e.renderOrder = -1; e.frustumCulled = false; e.visible = false; c.cena.add(e); return { e, m, sg }; });
}
// ---------- estado ----------
const cam = new THREE.PerspectiveCamera(70, 1, .03, 200); cam.rotation.order = 'YXZ';
let asp = 1; function tam() { const w = innerWidth, h = innerHeight; rend.setSize(w, h, false); asp = w / h; cam.aspect = asp; cam.updateProjectionMatrix(); } addEventListener('resize', tam); tam();
let atual = null, yaw = 0, pit = 0, vy = 0, vp = 0, zoom = 0, zoomA = 0, pos = new THREE.Vector3(), alvo = new THREE.Vector3(), via = null, noite = 0, noiteA = 0, tempo = 0, hist = [], mexeu = false;
const perto = (a, b) => { let d = (a - b) % TAU; if (d > Math.PI) d -= TAU; if (d < -Math.PI) d += TAU; return b + d; };
function titulo(n) { const e = $('nome'); e.classList.add('sai'); setTimeout(() => { e.children[0].textContent = C[n].t; e.children[1].textContent = C[n].p; e.classList.remove('sai'); }, 350); }
function chegou(n) { atual = n; const c = C[n]; $('portas').replaceChildren(...c.saidas.map(s => { const b = document.createElement('button'); b.className = 'porta'; b.innerHTML = `<i></i><span>${s.rot}</span>`; b.onclick = () => ir(s); s.b = b; return b; })); $('hora').hidden = !c.noite; $('voltar').hidden = !hist.length; titulo(n); c.saidas.forEach(s => carregar(s.para)); ambiente(); }
async function ir(s) { if (via) return; await carregar(s.para); hist.push(atual); $('portas').replaceChildren(); $('nome').classList.add('sai'); $('dica').style.opacity = 0; const B = C[s.para];
  via = { s, A: C[atual], B, para: s.para, t: 0, dur: s.folhas ? 5.6 : s.q ? 4.6 : 2.6, y0: yaw, p0: pit, y1: perto(-s.lon, yaw), pos0: pos.clone(), eu: B.eu ?? .5, re: B.re ?? 0, passou: false };
  const dentro = ((via.eu + .5) % 1 - .5) * TAU; via.giro = -dentro + s.lon; toca('passos', .5); if (s.som) setTimeout(() => toca(s.som, .55), 500); }
$('voltar').onclick = async () => { if (via || !hist.length) return; const n = hist.pop(); via = { corte: true, para: n, t: 0, dur: 1.2, A: C[atual], B: C[n] }; $('portas').replaceChildren(); };
$('hora').onclick = () => { noiteA = 1 - noiteA; $('hora').textContent = noiteA ? 'Amanhecer' : 'Anoitecer'; ambiente(); };
// ---------- som ----------
let som = false; const sons = {}; function aud(n) { if (!sons[n]) { sons[n] = new Audio(BASE + 'sons/' + n + '.mp3'); sons[n].preload = 'auto'; } return sons[n]; }
function toca(n, v) { if (!som) return; const a = aud(n); a.volume = v; a.currentTime = 0; a.play().catch(() => { }); } function ambiente() { const n = noiteA && C[atual]?.noite ? 'grilos' : 'passaros'; for (const k of ['grilos', 'passaros']) if (k !== n && sons[k]) sons[k].pause(); if (som) { const a = aud(n); a.loop = true; a.volume = ['sala', 'quarto'].includes(atual) ? .12 : .4; a.play().catch(() => { }); } }
$('som').onclick = () => { som = !som; $('som').textContent = som ? 'Desligar som' : 'Ligar som'; if (som) ambiente(); else Object.values(sons).forEach(a => a.pause()); };
// ---------- olhar ----------
const tela = rend.domElement, dedos = new Map(); let pin = 0;
tela.addEventListener('pointerdown', e => { dedos.set(e.pointerId, [e.clientX, e.clientY]); tela.setPointerCapture(e.pointerId); vy = vp = 0; pin = 0; });
tela.addEventListener('pointermove', e => { if (!dedos.has(e.pointerId)) return; const [x, y] = dedos.get(e.pointerId); dedos.set(e.pointerId, [e.clientX, e.clientY]); if (dedos.size == 2) { const [a, b] = [...dedos.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (pin) zoomA = Math.min(1, Math.max(-.3, zoomA + (d - pin) * .004)); pin = d; return; } if (via) return; const k = 1.15 * cam.fov * Math.PI / 180 / innerHeight; vy = (e.clientX - x) * k; vp = (e.clientY - y) * k; yaw += vy; pit += vp; mexeu = true; if (!hist.length) $('dica').style.opacity = .0; });
for (const n of ['pointerup', 'pointercancel']) tela.addEventListener(n, e => { dedos.delete(e.pointerId); pin = 0; });
// rolar para baixo anda para a frente; de frente para uma porta, continuar rolando entra nela
let rolou = 0; addEventListener('wheel', e => { e.preventDefault(); if (via) return; rolou = performance.now(); zoomA = Math.min(1, Math.max(-.3, zoomA + Math.max(-80, Math.min(80, e.deltaY)) * .0014)); mexeu = true;
  const s = C[atual].saidas.find(s => Math.abs(perto(-s.lon, yaw) - yaw) < .6); if (s && e.deltaY > 0 && zoomA >= .98 && zoom > .75) ir(s); }, { passive: false });
addEventListener('keydown', e => { if (e.key === 'ArrowLeft') vy = .03; if (e.key === 'ArrowRight') vy = -.03; if (e.key === 'ArrowUp' && !via) zoomA = Math.min(1, zoomA + .15); if (e.key === 'ArrowDown') zoomA = Math.max(-.3, zoomA - .15); if (e.key === 'Enter' && !via && document.activeElement === document.body) ir(C[atual].saidas[0]); });
const reset = c => c.mats?.forEach(m => { const u = m.uniforms; u.luz.value = 1; u.vao.value = 0; u.alfa.value = 1; u.mist.value = c.noite ? noite : 0; });
function desenhar(dt) {
  tempo += dt; noite += (noiteA - noite) * (1 - Math.exp(-dt * 1.1)); zoom += (zoomA - zoom) * (1 - Math.exp(-dt * 5)); rend.clear(); const c = C[atual]; reset(c);
  if (via) {
    via.t += dt / via.dur; const { s, A, B } = via, t = Math.min(1, via.t);
    if (via.corte || !s.q) {                                // passagem por fusão
      const k = sv(t); reset(B); if (!via.corte) { yaw = via.y0 + (via.y1 - via.y0) * sv(ent(0, .35, t)); pit = via.p0 * (1 - k); pos.lerpVectors(via.pos0, s.ponto.clone().multiplyScalar(.35), sv(ent(.1, .75, t))); }
      const yB = via.corte ? yaw : -(((via.eu + .5) % 1) - .5) * TAU; const f = sv(ent(.45, 1, t)); cam.fov = fov(); cam.updateProjectionMatrix();
      cam.position.set(0, 0, (1 - f) * (via.corte ? 0 : .5)); cam.rotation.set(0, via.corte ? yaw : yB, 0); rend.render(B.cena, cam); rend.clearDepth(); A.mats.forEach(m => m.uniforms.alfa.value = 1 - f); cam.position.copy(pos); cam.rotation.set(pit, yaw, 0); rend.render(A.cena, cam);
      if (t >= 1) { pos.set(0, 0, 0); zoom = zoomA = 0; pit = 0; if (!via.corte) yaw = yB; const p = via.para; via = null; chegou(p); }
    } else {                                                // anda pela porta: o cômodo seguinte está de fato atrás dela
      yaw = via.y0 + (via.y1 - via.y0) * sv(ent(0, .28, t)); pit = via.p0 * (1 - sv(ent(0, .3, t))); zoom = zoomA = zoom * .95;
      const n = dirUV(s.u, .5), total = s.d + via.re, anda = sv(ent(.12, 1, t)) * total, desvio = sv(ent(.1, .45, t)); const p = via.pos0.clone().multiplyScalar(1 - desvio).addScaledVector(n, anda * 1);
      p.y += Math.sin(anda * 5.2) * .018 * Math.sin(Math.PI * ent(.12, 1, t)); const lado = Math.sin(anda * 2.6) * .012; p.x += lado;
      const cb = n.clone().multiplyScalar(total); const naB = p.clone().sub(cb).applyAxisAngle(new THREE.Vector3(0, 1, 0), via.giro), yB = yaw + via.giro; reset(B); cam.fov = fov(); cam.updateProjectionMatrix();
      const pass = anda > s.d - .12; B.mats.forEach(m => m.uniforms.luz.value = s.folhas ? .5 + .5 * sv(ent(s.d * .6, total, anda)) : 1.1 - .1 * sv(ent(s.d * .4, total, anda)));
      cam.position.copy(naB); cam.rotation.set(pit, yB, 0); rend.render(B.cena, cam);
      if (!pass) { rend.clearDepth(); const ab = s.folhas ? sv(ent(.14, .42, t)) : 0; A.mats.forEach(m => { m.uniforms.hq.value.set(...s.q); m.uniforms.vao.value = s.folhas ? 1 : sv(ent(.12, .42, t)); m.uniforms.alfa.value = 1 - sv(ent(s.d - .55, s.d - .12, anda)) * .6; }); s.f?.forEach(f => { f.e.visible = true; f.e.rotation.y = f.sg * ab * 1.75; f.m.uniforms.luz.value = 1 - .5 * ab; }); cam.position.copy(p); cam.rotation.set(pit, yaw, 0); rend.render(A.cena, cam); }
      if (t >= 1) { s.f?.forEach(f => f.e.visible = false); A.mats.forEach(m => m.uniforms.vao.value = 0); yaw = yB; pos.set(0, 0, 0); const d = via.para; via = null; chegou(d); }
    }
    return;
  }
  if (!dedos.size) { yaw += vy * dt * 60 * .9; pit += vp * dt * 60 * .9; vy *= Math.exp(-dt * 3.6); vp *= Math.exp(-dt * 3.6); if (!mexeu && atual === 'rua') yaw += (-.0 - yaw) * (1 - Math.exp(-dt * .55)); }
  pit = Math.max(-1.1, Math.min(1.1, pit)); const fr = new THREE.Vector3(-Math.sin(yaw), 0, -Math.cos(yaw)); alvo.copy(fr).multiplyScalar(zoom * (atual === 'rua' ? 1.4 : .8)); pos.lerp(alvo, 1 - Math.exp(-dt * 6));
  cam.fov = fov(); cam.position.copy(pos).add(new THREE.Vector3(Math.sin(tempo * .6) * .02, Math.sin(tempo * .9) * .012, 0)); cam.rotation.set(pit, yaw, 0); cam.updateProjectionMatrix(); cam.updateMatrixWorld(); rend.render(c.cena, cam);
  for (const s of c.saidas) if (s.b) { const v = s.rotulo.clone().project(cam), ok = v.z < 1 && Math.abs(v.x) < 1.25 && s.rotulo.clone().applyMatrix4(cam.matrixWorldInverse).z < 0; s.b.style.visibility = ok ? 'visible' : 'hidden'; s.b.style.transform = `translate(${(v.x * .5 + .5) * innerWidth}px,${(-v.y * .5 + .5) * innerHeight}px) translate(-50%,-30px)`; }
}
function fov() { return asp < 1 ? 86 - zoom * 8 : 66 - zoom * 6; }
const ini = q0.get('c') || 'rua'; await carregar(ini); yaw = -((C[ini].olhar ?? .5) - .5) * TAU; chegou(ini); $('carga').style.opacity = 0; setTimeout(() => $('carga').remove(), 1000);
window.casa = { desenhar, ir: n => ir(C[atual].saidas[n || 0]), set: o => { if ('yaw' in o) { yaw = o.yaw; mexeu = true; } if ('pit' in o) pit = o.pit; if ('noite' in o) noiteA = o.noite; if ('zoom' in o) zoomA = o.zoom; }, get atual() { return atual; }, get via() { return !!via; }, carregar };
if (!manual) { let u = performance.now(); rend.setAnimationLoop(t => { desenhar(Math.min(.05, Math.max(0, (t - u) / 1000))); u = t; }); }
window.pronto = true;
