"use strict";

/**
 * Motor de IA local — Agro Pachamarca
 * ====================================
 *
 * Sistema de recomendacion agroecologico basado en scoring multifactor,
 * con una base de 24 cultivos representativos de la Sierra peruana
 * organizados por pisos ecologicos (segun Pulgar Vidal):
 *
 *   - Yunga / Valle interandino   (1500 - 2500 msnm)
 *   - Quechua                     (2300 - 3500 msnm)
 *   - Suni / Jalca                (3500 - 4000 msnm)
 *   - Puna                        (4000 - 4500 msnm)
 *
 * Cada cultivo tiene un perfil agroecologico (altitud ideal, temp. minima,
 * precipitacion semanal preferida y meses de siembra). La probabilidad se
 * calcula como combinacion ponderada de la cercania del input a esos
 * valores ideales, normalizada por softmax sobre el top-N.
 *
 * Tambien provee pronostico climatico mock y evaluacion de riesgo
 * (helada / lluvia / granizada / sequia / ola de calor).
 */

const CULTIVOS_SIERRA = [
  // ===== TUBÉRCULOS =====
  { nombre: "Papa blanca",        grupo: "Tubérculo",        emoji: "🥔",
    altMin: 2800, altMax: 4200, altIdeal: 3500, tminIdeal: 5,  tmaxIdeal: 18, precipSemanaIdeal: 15, mesesSiembra: [9,10,11,12],
    notas: "Cultivo emblemático andino. Variedades canchán, perricholi, yungay." },
  { nombre: "Papa nativa",        grupo: "Tubérculo",        emoji: "🥔",
    altMin: 3200, altMax: 4500, altIdeal: 3900, tminIdeal: 2,  tmaxIdeal: 14, precipSemanaIdeal: 18, mesesSiembra: [9,10,11],
    notas: "Más de 3000 variedades nativas. Alto valor gastronómico y exportación." },
  { nombre: "Olluco",             grupo: "Tubérculo andino", emoji: "🍠",
    altMin: 3000, altMax: 4000, altIdeal: 3500, tminIdeal: 3,  tmaxIdeal: 16, precipSemanaIdeal: 15, mesesSiembra: [9,10],
    notas: "Tubérculo andino mucilaginoso, base de la olluquito con charqui." },
  { nombre: "Oca",                grupo: "Tubérculo andino", emoji: "🍠",
    altMin: 3200, altMax: 4000, altIdeal: 3600, tminIdeal: 3,  tmaxIdeal: 16, precipSemanaIdeal: 14, mesesSiembra: [9,10],
    notas: "Tubérculo dulce post-asoleado. Resistente a heladas leves." },
  { nombre: "Mashua",             grupo: "Tubérculo andino", emoji: "🍠",
    altMin: 3000, altMax: 4000, altIdeal: 3500, tminIdeal: 4,  tmaxIdeal: 17, precipSemanaIdeal: 14, mesesSiembra: [9,10],
    notas: "Conocida como añu o izaño. Repele plagas naturalmente." },

  // ===== GRANOS Y CEREALES =====
  { nombre: "Maíz amiláceo",      grupo: "Cereal",           emoji: "🌽",
    altMin: 1800, altMax: 3500, altIdeal: 2800, tminIdeal: 8,  tmaxIdeal: 22, precipSemanaIdeal: 20, mesesSiembra: [9,10,11],
    notas: "Maíz blanco grande del Cusco / Huancayo. Para mote y cancha." },
  { nombre: "Trigo",              grupo: "Cereal",           emoji: "🌾",
    altMin: 2500, altMax: 3800, altIdeal: 3000, tminIdeal: 5,  tmaxIdeal: 20, precipSemanaIdeal: 12, mesesSiembra: [11,12,1],
    notas: "Cereal de invierno andino, ciclo 5-7 meses." },
  { nombre: "Cebada",             grupo: "Cereal",           emoji: "🌾",
    altMin: 2800, altMax: 4100, altIdeal: 3400, tminIdeal: 2,  tmaxIdeal: 18, precipSemanaIdeal: 10, mesesSiembra: [11,12,1,2],
    notas: "El cereal más rústico de altura. Resiste heladas moderadas." },
  { nombre: "Avena forrajera",    grupo: "Forraje",          emoji: "🌾",
    altMin: 2500, altMax: 4000, altIdeal: 3300, tminIdeal: 4,  tmaxIdeal: 18, precipSemanaIdeal: 12, mesesSiembra: [11,12,1],
    notas: "Soporte ganadero. Heno y silaje para vacunos y ovinos." },

  // ===== GRANOS ANDINOS (PSEUDOCEREALES) =====
  { nombre: "Quinua",             grupo: "Grano andino",     emoji: "🌾",
    altMin: 2500, altMax: 4000, altIdeal: 3500, tminIdeal: 3,  tmaxIdeal: 18, precipSemanaIdeal: 12, mesesSiembra: [9,10,11,12],
    notas: "Superalimento exportable. Variedades blanca, roja y negra." },
  { nombre: "Cañihua",            grupo: "Grano andino",     emoji: "🌾",
    altMin: 3500, altMax: 4400, altIdeal: 4000, tminIdeal: -2, tmaxIdeal: 15, precipSemanaIdeal: 10, mesesSiembra: [9,10],
    notas: "Resistente a heladas hasta -8 °C. Alta concentración proteica." },
  { nombre: "Kiwicha (amaranto)", grupo: "Grano andino",     emoji: "🌾",
    altMin: 1400, altMax: 3000, altIdeal: 2400, tminIdeal: 8,  tmaxIdeal: 24, precipSemanaIdeal: 15, mesesSiembra: [10,11,12],
    notas: "16% de proteína. Sin gluten, libre de saponinas." },

  // ===== LEGUMINOSAS =====
  { nombre: "Haba",               grupo: "Leguminosa",       emoji: "🫘",
    altMin: 2300, altMax: 3800, altIdeal: 3000, tminIdeal: 5,  tmaxIdeal: 20, precipSemanaIdeal: 14, mesesSiembra: [9,10,11],
    notas: "Fija nitrógeno al suelo. Asocia bien con papa y maíz." },
  { nombre: "Arveja",             grupo: "Leguminosa",       emoji: "🫛",
    altMin: 2000, altMax: 3500, altIdeal: 2700, tminIdeal: 6,  tmaxIdeal: 20, precipSemanaIdeal: 12, mesesSiembra: [9,10,11],
    notas: "Ciclo corto (3-4 meses). Verde o seca." },
  { nombre: "Tarwi (chocho)",     grupo: "Leguminosa",       emoji: "🫘",
    altMin: 2500, altMax: 3800, altIdeal: 3100, tminIdeal: 4,  tmaxIdeal: 18, precipSemanaIdeal: 12, mesesSiembra: [10,11,12],
    notas: "44% de proteína. Resistente a sequías y heladas leves." },

  // ===== FRUTALES =====
  { nombre: "Palta (Hass / Fuerte)", grupo: "Frutal",        emoji: "🥑",
    altMin: 1500, altMax: 2400, altIdeal: 2000, tminIdeal: 12, tmaxIdeal: 26, precipSemanaIdeal: 18, mesesSiembra: [10,11,12],
    notas: "Frutal estrella de valles interandinos. Hass exportable." },
  { nombre: "Lúcuma",             grupo: "Frutal",           emoji: "🍑",
    altMin: 1500, altMax: 2700, altIdeal: 2200, tminIdeal: 10, tmaxIdeal: 24, precipSemanaIdeal: 12, mesesSiembra: [9,10,11],
    notas: "Pulpa amarilla harinosa. Helados, postres y exportación." },
  { nombre: "Granadilla",         grupo: "Frutal",           emoji: "🍈",
    altMin: 1800, altMax: 2800, altIdeal: 2300, tminIdeal: 10, tmaxIdeal: 22, precipSemanaIdeal: 18, mesesSiembra: [9,10,11],
    notas: "Pasiflora andina dulce. Demanda creciente en Lima." },
  { nombre: "Tomate de árbol",    grupo: "Frutal",           emoji: "🍅",
    altMin: 1800, altMax: 3000, altIdeal: 2400, tminIdeal: 10, tmaxIdeal: 22, precipSemanaIdeal: 18, mesesSiembra: [9,10,11],
    notas: "Frutal arbustivo, también conocido como sachatomate." },
  { nombre: "Aguaymanto",         grupo: "Frutal",           emoji: "🟡",
    altMin: 2000, altMax: 3300, altIdeal: 2800, tminIdeal: 8,  tmaxIdeal: 22, precipSemanaIdeal: 15, mesesSiembra: [9,10,11],
    notas: "Golden berry. Alto valor en mercados USA / Europa." },
  { nombre: "Tuna",               grupo: "Frutal",           emoji: "🌵",
    altMin: 1800, altMax: 3200, altIdeal: 2500, tminIdeal: 6,  tmaxIdeal: 24, precipSemanaIdeal: 6,  mesesSiembra: [10,11,12],
    notas: "Resistente a sequía. Fruta y hospedero de cochinilla (tinte)." },
  { nombre: "Capulí",             grupo: "Frutal",           emoji: "🍒",
    altMin: 2200, altMax: 3500, altIdeal: 2800, tminIdeal: 6,  tmaxIdeal: 20, precipSemanaIdeal: 12, mesesSiembra: [9,10],
    notas: "Cerezo andino, frutal de cercos y patios rurales." },

  // ===== HORTALIZAS =====
  { nombre: "Cebolla",            grupo: "Hortaliza",        emoji: "🧅",
    altMin: 2200, altMax: 3500, altIdeal: 2800, tminIdeal: 6,  tmaxIdeal: 22, precipSemanaIdeal: 10, mesesSiembra: [9,10,11],
    notas: "Cultivo de alta rentabilidad. Variedades roja arequipeña." },
  { nombre: "Zanahoria",          grupo: "Hortaliza",        emoji: "🥕",
    altMin: 2200, altMax: 3500, altIdeal: 2800, tminIdeal: 6,  tmaxIdeal: 20, precipSemanaIdeal: 12, mesesSiembra: [9,10,11,12],
    notas: "Ciclo corto (3-4 meses). Buena para rotaciones." }
];

function round(n, d = 2) {
  const f = Math.pow(10, d);
  return Math.round(n * f) / f;
}

function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }

function scoreCultivo(c, inp) {
  const alt = inp.altitud_msnm != null ? Number(inp.altitud_msnm) : 3200;
  const margenAlt = 250;
  if (alt < c.altMin - margenAlt || alt > c.altMax + margenAlt) return 0;

  const altSpread = Math.max(200, (c.altMax - c.altMin) / 2);
  const sAlt = clamp(1 - Math.abs(alt - c.altIdeal) / (altSpread * 1.5), 0, 1);

  const tmin = inp.temp_min_c != null ? Number(inp.temp_min_c) : c.tminIdeal;
  const sT = clamp(1 - Math.abs(tmin - c.tminIdeal) / 12, 0, 1);

  const precip = inp.precipitacion_mm_semana != null ? Number(inp.precipitacion_mm_semana) : c.precipSemanaIdeal;
  const sP = clamp(1 - Math.abs(precip - c.precipSemanaIdeal) / 30, 0, 1);

  const mes = inp.mes ? Number(inp.mes) : null;
  const sMes = mes ? (c.mesesSiembra.includes(mes) ? 1.0 : 0.55) : 0.85;

  return 0.45 * sAlt + 0.20 * sT + 0.15 * sP + 0.20 * sMes;
}

function recomendarCultivos(input) {
  const top = Math.max(1, Math.min(10, Number(input.top) || 5));

  const scored = CULTIVOS_SIERRA.map((c) => ({
    cultivo: c.nombre,
    grupo: c.grupo,
    emoji: c.emoji,
    notas: c.notas,
    altIdeal: c.altIdeal,
    score: scoreCultivo(c, input)
  })).filter((c) => c.score > 0);

  scored.sort((a, b) => b.score - a.score);
  const topResults = scored.slice(0, top);

  const sumScores = topResults.reduce((s, x) => s + x.score, 0) || 1;
  const ranked = topResults.map((c, i) => ({
    rank: i + 1,
    cultivo: c.cultivo,
    grupo: c.grupo,
    emoji: c.emoji,
    notas: c.notas,
    altitud_ideal_msnm: c.altIdeal,
    probabilidad: round(c.score / sumScores, 4),
    score: round(c.score, 4)
  }));

  return {
    modelo: `scoring-agroecologico-v2 (motor IA Node.js · base ${CULTIVOS_SIERRA.length} cultivos Sierra)`,
    entrada: input,
    top: ranked,
    top3: ranked.slice(0, 3)
  };
}

function listarCultivos() {
  return CULTIVOS_SIERRA.map((c) => ({
    nombre: c.nombre,
    grupo: c.grupo,
    emoji: c.emoji,
    altMin: c.altMin,
    altMax: c.altMax,
    notas: c.notas
  }));
}

function pronostico7Dias(lat, lng) {
  const hoy = new Date();
  hoy.setHours(0, 0, 0, 0);
  const seed = Math.abs(Math.floor(lat * 1000) + Math.floor(lng * 1000)) % 997;
  const dias = [];
  for (let i = 0; i < 7; i++) {
    const d = new Date(hoy);
    d.setDate(d.getDate() + i);
    const wobble = 0.5 * Math.sin((seed + i * 13) / 7.0);
    const tmin = 4 + wobble * 3 + (lat < -11 ? 0.15 : -0.5);
    const tmax = 18 + wobble * 4;
    const probLluvia = Math.max(0.05, Math.min(0.85, 0.25 + 0.08 * Math.sin((seed + i) / 5.0)));
    dias.push({
      fecha: d.toISOString().slice(0, 10),
      temp_min_c: round(tmin, 1),
      temp_max_c: round(tmax, 1),
      prob_precipitacion: round(probLluvia, 2),
      descripcion: "Sintético (motor IA local)"
    });
  }
  return { fuente: "mock-local-node", lat, lng, dias };
}

function estimarAltitudPeru(lat, lng) {
  if (lng > -72) return 250;
  if (lng < -78) return 80;
  const sierraCenter = -75;
  const sierraScore = Math.max(0, 1 - Math.abs(lng - sierraCenter) / 3.5);
  const lat_factor = (lat > -16 && lat < -8) ? 1.0 : 0.7;
  return Math.round(2500 + sierraScore * lat_factor * 1700);
}

function evaluarRiesgo({ lat, lng, temp_min_proximas_24h, prob_precipitacion, temp_max_proximas_24h }) {
  const alertas = [];
  let nivel = "bajo";

  const tmin = temp_min_proximas_24h != null ? Number(temp_min_proximas_24h) : null;
  const tmax = temp_max_proximas_24h != null ? Number(temp_max_proximas_24h) : null;
  const prob = prob_precipitacion != null ? Number(prob_precipitacion) : null;

  if (tmin != null && tmin <= 0) {
    alertas.push({ tipo: "helada", severidad: "alta",
      mensaje: "Temperatura mínima ≤ 0 °C en las próximas 24 h. Proteger cultivos sensibles (riesgo de helada)." });
    nivel = "alto";
  }
  if (prob != null && prob >= 0.7) {
    alertas.push({ tipo: "precipitacion", severidad: "media",
      mensaje: "Alta probabilidad de lluvia. Verificar drenaje y postergar labores de campo (riesgo de lluvias)." });
    if (nivel === "bajo") nivel = "medio";
  }
  if (prob != null && prob >= 0.85 && tmin != null && tmin <= 2) {
    alertas.push({ tipo: "granizada", severidad: "alta",
      mensaje: "Combinación de baja temperatura y alta humedad: posible granizada. Considera mallas antigranizo." });
    nivel = "alto";
  }
  if (prob != null && prob < 0.1 && tmax != null && tmax >= 25) {
    alertas.push({ tipo: "sequia", severidad: "media",
      mensaje: "Baja precipitación y temperaturas altas. Activar riego suplementario." });
    if (nivel === "bajo") nivel = "medio";
  }
  if (tmax != null && tmax >= 28) {
    alertas.push({ tipo: "ola_calor", severidad: "media",
      mensaje: "Ola de calor anómala para la sierra. Vigilar estrés hídrico en frutales." });
    if (nivel === "bajo") nivel = "medio";
  }

  return { ts: new Date().toISOString(), lat, lng, nivel, alertas };
}

module.exports = {
  CULTIVOS_SIERRA,
  recomendarCultivos,
  listarCultivos,
  pronostico7Dias,
  evaluarRiesgo,
  estimarAltitudPeru
};
