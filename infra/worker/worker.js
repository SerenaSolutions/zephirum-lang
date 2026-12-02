// zqeaVerify — verificador público de recibo Z-QEA.
// Matemática no centro, em três decisões explícitas:
//
// 1. SHA3-256 implementado aqui (Keccak-f[1600]) e conferido contra os vetores
//    oficiais: "" -> a7ffc6f8..., "abc" -> 3a985da7...
// 2. Canonicalização JCS (RFC 8785): chaves ordenadas por code unit UTF-16,
//    sem espaços, strings com escape mínimo. Sem isso, dois sistemas calculam
//    selos diferentes para o mesmo dado.
// 3. Números não inteiros são RECUSADOS. Formatação de ponto flutuante difere
//    entre linguagens (1.8899509952982437e-40), e um selo que depende de como
//    o número é impresso não é prova de nada. Recibo com float recebe REFUSED,
//    nunca INTEGRAL por sorte de formatação.

const M64 = (1n << 64n) - 1n;
const RC = [
  0x0000000000000001n, 0x0000000000008082n, 0x800000000000808an, 0x8000000080008000n,
  0x000000000000808bn, 0x0000000080000001n, 0x8000000080008081n, 0x8000000000008009n,
  0x000000000000008an, 0x0000000000000088n, 0x0000000080008009n, 0x000000008000000an,
  0x000000008000808bn, 0x800000000000008bn, 0x8000000000008089n, 0x8000000000008003n,
  0x8000000000008002n, 0x8000000000000080n, 0x000000000000800an, 0x800000008000000an,
  0x8000000080008081n, 0x8000000000008080n, 0x0000000080000001n, 0x8000000080008008n,
];
const RR = [[0, 36, 3, 41, 18], [1, 44, 10, 45, 2], [62, 6, 43, 15, 61], [28, 55, 25, 21, 56], [27, 20, 39, 8, 14]];
const rotl = (x, n) => (n === 0 ? x : (((x << BigInt(n)) | (x >> BigInt(64 - n))) & M64));

function keccakF(st) {
  for (let r = 0; r < 24; r++) {
    const C = [];
    for (let x = 0; x < 5; x++) C[x] = st[x] ^ st[x + 5] ^ st[x + 10] ^ st[x + 15] ^ st[x + 20];
    for (let x = 0; x < 5; x++) {
      const D = C[(x + 4) % 5] ^ rotl(C[(x + 1) % 5], 1);
      for (let y = 0; y < 25; y += 5) st[y + x] ^= D;
    }
    const B = new Array(25).fill(0n);
    for (let x = 0; x < 5; x++) for (let y = 0; y < 5; y++) B[y + 5 * ((2 * x + 3 * y) % 5)] = rotl(st[x + 5 * y], RR[x][y]);
    for (let y = 0; y < 25; y += 5) for (let x = 0; x < 5; x++) st[y + x] = B[y + x] ^ ((~B[y + ((x + 1) % 5)] & M64) & B[y + ((x + 2) % 5)]);
    st[0] ^= RC[r];
  }
  return st;
}

function sha3_256(texto) {
  const rate = 136;
  const data = new TextEncoder().encode(texto);
  const padLen = rate - (data.length % rate);
  const full = new Uint8Array(data.length + padLen);
  full.set(data);
  full[data.length] ^= 0x06;
  full[full.length - 1] ^= 0x80;
  const st = new Array(25).fill(0n);
  const view = new DataView(full.buffer);
  for (let off = 0; off < full.length; off += rate) {
    for (let i = 0; i < rate / 8; i++) st[i] ^= view.getBigUint64(off + i * 8, true);
    keccakF(st);
  }
  let out = "";
  for (let i = 0; i < 4; i++) {
    const w = st[i] & M64;
    for (let k = 0; k < 8; k++) out += Number((w >> BigInt(8 * k)) & 0xffn).toString(16).padStart(2, "0");
  }
  return out;
}

// ---- JCS (RFC 8785) ----
function jcs(valor, caminho, problemas) {
  if (valor === null) return "null";
  const t = typeof valor;
  if (t === "string") return JSON.stringify(valor);
  if (t === "boolean") return valor ? "true" : "false";
  if (t === "number") {
    if (!Number.isFinite(valor)) { problemas.push(`${caminho}: numero nao finito`); return "null"; }
    if (!Number.isInteger(valor)) {
      problemas.push(`${caminho}: numero nao inteiro (${valor}). Recusado: formato de float nao e portavel entre linguagens`);
      return "0";
    }
    if (!Number.isSafeInteger(valor)) { problemas.push(`${caminho}: inteiro fora do intervalo seguro`); return "0"; }
    return String(valor);
  }
  if (Array.isArray(valor)) {
    return "[" + valor.map((v, i) => jcs(v, `${caminho}[${i}]`, problemas)).join(",") + "]";
  }
  if (t === "object") {
    const chaves = Object.keys(valor).sort();
    return "{" + chaves.map((k) => JSON.stringify(k) + ":" + jcs(valor[k], caminho ? `${caminho}.${k}` : k, problemas)).join(",") + "}";
  }
  problemas.push(`${caminho}: tipo nao suportado (${t})`);
  return "null";
}

// Corpo selado, reconstruido por tipo quando o recibo nao traz o corpo explicito.
function corpoDoRecibo(r) {
  if (r.corpo && typeof r.corpo === "object") return r.corpo;
  const c = {};
  const campos = ["versao", "tipo", "url", "titulo", "texto_sha3", "texto_chars", "emitido_em", "prev_sha3",
    "oracle", "n", "shots", "seed", "family", "epsilon", "verdict", "modo", "refusal_reason",
    "p0", "banda", "error_bound", "regra"];
  for (const k of campos) if (r[k] !== undefined) c[k] = r[k];
  return Object.keys(c).length ? c : null;
}


const CORS = {
  "access-control-allow-origin": "*",
  "access-control-allow-methods": "GET, POST, OPTIONS",
  "access-control-allow-headers": "content-type",
};
const json = (o, s = 200) => new Response(JSON.stringify(o, null, 2), { status: s, headers: { ...CORS, "content-type": "application/json" } });

export default {
  async fetch(req) {
    if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: CORS });
    if (req.method === "GET") {
      const vazio = sha3_256("");
      const abc = sha3_256("abc");
      const ok = vazio === "a7ffc6f8bf1ed76651c14756a061d662f580ff4de43b49fa82d80a4b80f8434a"
        && abc === "3a985da74fe225b2045c172d6bd390bd855f086e3e9d525b46bfe24511431532";
      return json({ servico: "zqea-verify/1.0.0 (worker)", veredito: ok ? "1" : "REFUSED",
        autoteste: { vetor_vazio: vazio, vetor_abc: abc, vetores_oficiais_conferem: ok },
        uso: { metodo: "POST", corpo: { recibo: { "...": "recibo Z-QEA" } } } });
    }
    let body = {};
    try { body = await req.json(); } catch { return json({ veredito: "REFUSED", motivo: "corpo nao e JSON" }, 400); }
    const recibo = body.recibo || body;
    if (!recibo || typeof recibo !== "object" || !recibo.selo) return json({ veredito: "REFUSED", motivo: "recibo ou selo ausente" }, 400);
    const corpo2 = corpoDoRecibo(recibo);
    if (!corpo2) return json({ veredito: "REFUSED", motivo: "envie o campo corpo" }, 422);
    const problemas = [];
    const canonico = jcs(corpo2, "", problemas);
    if (problemas.length) return json({ veredito: "REFUSED", motivo: "valor nao portavel", detalhes: problemas.slice(0, 8) }, 422);
    const calculado = sha3_256(canonico);
    const declarado = String(recibo.selo).toLowerCase().trim();
    const integral = calculado === declarado;
    return json({ veredito: integral ? "INTEGRAL" : "VIOLADO", algoritmo: "SHA3-256",
      canonicalizacao: "JCS/RFC 8785", selo_declarado: declarado, selo_calculado: calculado,
      bytes_canonicos: new TextEncoder().encode(canonico).length }, integral ? 200 : 409);
  },
};
