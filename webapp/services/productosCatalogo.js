"use strict";

/**
 * Catalogo de productos sugeridos para los 24 cultivos de la Sierra peruana.
 * Cada cultivo tiene entre 2-4 productos esenciales:
 *   - Semilla / planton / esqueje
 *   - Fertilizante o abono
 *   - Proteccion fitosanitaria
 *   - Insumo especializado (riego, tutorado, etc.)
 */

const base = [
  { nombre: "Abono orgánico (humus de lombriz)", categoria: "Fertilizante orgánico", unidad: "kg", precioReferencial: 3.5,  stockSugerido: 50 },
  { nombre: "Bioestimulante foliar",              categoria: "Bioinsumo",            unidad: "L",  precioReferencial: 22,   stockSugerido: 5  },
  { nombre: "Guano de isla",                      categoria: "Fertilizante orgánico", unidad: "kg", precioReferencial: 4.2,  stockSugerido: 80 }
];

const porCultivo = {
  // ===== TUBÉRCULOS =====
  papa: [
    { nombre: "Semilla certificada de papa (canchán)", categoria: "Semilla",       unidad: "kg",   precioReferencial: 4.8,  stockSugerido: 80 },
    { nombre: "Fungicida para tizón tardío",            categoria: "Protección",    unidad: "L",    precioReferencial: 38,   stockSugerido: 4  },
    { nombre: "Fertilizante NPK 20-20-20",              categoria: "Fertilizante",  unidad: "kg",   precioReferencial: 6.2,  stockSugerido: 60 },
    { nombre: "Insecticida contra polilla de la papa",  categoria: "Protección",    unidad: "L",    precioReferencial: 32,   stockSugerido: 3  }
  ],
  "papa nativa": [
    { nombre: "Semilla papa nativa (yawar, chaucha, qompis)", categoria: "Semilla",      unidad: "kg",  precioReferencial: 8.5, stockSugerido: 40 },
    { nombre: "Trichoderma sp. (control biológico)",          categoria: "Bioinsumo",    unidad: "kg",  precioReferencial: 28,  stockSugerido: 3  },
    { nombre: "Roca fosfórica",                                categoria: "Fertilizante", unidad: "kg",  precioReferencial: 3.8, stockSugerido: 50 }
  ],
  olluco: [
    { nombre: "Tubérculo-semilla de olluco",  categoria: "Semilla",     unidad: "kg",  precioReferencial: 6.5,  stockSugerido: 30 },
    { nombre: "Compost de corral",            categoria: "Fertilizante", unidad: "kg",  precioReferencial: 2.8,  stockSugerido: 80 }
  ],
  oca: [
    { nombre: "Tubérculo-semilla de oca",     categoria: "Semilla",     unidad: "kg",  precioReferencial: 6.0,  stockSugerido: 30 },
    { nombre: "Ceniza vegetal (corrector pH)", categoria: "Fertilizante", unidad: "kg", precioReferencial: 1.8,  stockSugerido: 40 }
  ],
  mashua: [
    { nombre: "Tubérculo-semilla de mashua",  categoria: "Semilla",     unidad: "kg",  precioReferencial: 6.5,  stockSugerido: 25 },
    { nombre: "Estiércol descompuesto",       categoria: "Fertilizante orgánico", unidad: "kg", precioReferencial: 1.5, stockSugerido: 100 }
  ],

  // ===== CEREALES =====
  "maiz amilaceo": [
    { nombre: "Semilla de maíz amiláceo (blanco gigante / cusqueño)", categoria: "Semilla", unidad: "kg", precioReferencial: 9.5, stockSugerido: 40 },
    { nombre: "Fertilizante NPK 20-20-20", categoria: "Fertilizante", unidad: "kg", precioReferencial: 6.2, stockSugerido: 60 },
    { nombre: "Herbicida selectivo para maíz", categoria: "Protección", unidad: "L", precioReferencial: 28, stockSugerido: 3 }
  ],
  trigo: [
    { nombre: "Semilla de trigo (variedad andina)", categoria: "Semilla",      unidad: "kg", precioReferencial: 7.2,  stockSugerido: 40 },
    { nombre: "Fungicida para roya amarilla",       categoria: "Protección",   unidad: "L",  precioReferencial: 35,   stockSugerido: 3  }
  ],
  cebada: [
    { nombre: "Semilla de cebada",                     categoria: "Semilla",    unidad: "kg", precioReferencial: 6.8, stockSugerido: 35 },
    { nombre: "Herbicida selectivo para gramíneas",    categoria: "Protección", unidad: "L",  precioReferencial: 30,  stockSugerido: 2  }
  ],
  "avena forrajera": [
    { nombre: "Semilla de avena forrajera",   categoria: "Semilla",      unidad: "kg",  precioReferencial: 4.2,  stockSugerido: 60 },
    { nombre: "Urea agrícola",                categoria: "Fertilizante", unidad: "kg",  precioReferencial: 3.5,  stockSugerido: 100 }
  ],

  // ===== GRANOS ANDINOS =====
  quinua: [
    { nombre: "Semilla de quinua (blanca / pasankalla / negra collana)", categoria: "Semilla", unidad: "kg", precioReferencial: 18, stockSugerido: 20 },
    { nombre: "Trampa cromática amarilla para aves", categoria: "Protección", unidad: "unidad", precioReferencial: 15, stockSugerido: 6 },
    { nombre: "Biofungicida para mildiu de la quinua", categoria: "Bioinsumo", unidad: "L", precioReferencial: 34, stockSugerido: 2 }
  ],
  cañihua: [
    { nombre: "Semilla de cañihua (cupi / Illpa Inia)", categoria: "Semilla",        unidad: "kg",  precioReferencial: 22, stockSugerido: 12 },
    { nombre: "Bioestimulante a base de algas",          categoria: "Bioinsumo",      unidad: "L",   precioReferencial: 26, stockSugerido: 4 }
  ],
  kiwicha: [
    { nombre: "Semilla de kiwicha (Oscar Blanco / Centenario)", categoria: "Semilla",      unidad: "kg",  precioReferencial: 20, stockSugerido: 12 },
    { nombre: "Bomba aspersora 20 L",                            categoria: "Herramienta",  unidad: "unidad", precioReferencial: 180, stockSugerido: 1 }
  ],

  // ===== LEGUMINOSAS =====
  haba: [
    { nombre: "Semilla de haba (verde, pacae, andina)", categoria: "Semilla",    unidad: "kg", precioReferencial: 11.5, stockSugerido: 25 },
    { nombre: "Inoculante para leguminosas (Rhizobium)", categoria: "Bioinsumo", unidad: "kg", precioReferencial: 18,   stockSugerido: 5  }
  ],
  arveja: [
    { nombre: "Semilla de arveja",                   categoria: "Semilla",     unidad: "kg",     precioReferencial: 12.5, stockSugerido: 25 },
    { nombre: "Tutorado y rafia agrícola",            categoria: "Herramienta", unidad: "paquete", precioReferencial: 24,  stockSugerido: 3 }
  ],
  "tarwi": [
    { nombre: "Semilla de tarwi (chocho)",          categoria: "Semilla",      unidad: "kg",  precioReferencial: 14, stockSugerido: 20 },
    { nombre: "Inoculante específico para tarwi",    categoria: "Bioinsumo",    unidad: "kg",  precioReferencial: 20, stockSugerido: 4 }
  ],

  // ===== FRUTALES =====
  palta: [
    { nombre: "Plantón injertado de palta Hass",     categoria: "Plantón",       unidad: "unidad", precioReferencial: 14, stockSugerido: 40 },
    { nombre: "Plantón injertado de palta Fuerte",   categoria: "Plantón",       unidad: "unidad", precioReferencial: 12, stockSugerido: 40 },
    { nombre: "Corrector de calcio y boro",          categoria: "Fertilizante",  unidad: "kg",     precioReferencial: 19, stockSugerido: 10 },
    { nombre: "Aceite agrícola contra arañita roja", categoria: "Protección",    unidad: "L",      precioReferencial: 28, stockSugerido: 3  }
  ],
  lucuma: [
    { nombre: "Plantón injertado de lúcuma",   categoria: "Plantón",       unidad: "unidad", precioReferencial: 16, stockSugerido: 25 },
    { nombre: "Fertilizante completo frutales", categoria: "Fertilizante",  unidad: "kg",     precioReferencial: 8.5, stockSugerido: 25 }
  ],
  granadilla: [
    { nombre: "Plantón de granadilla",           categoria: "Plantón",      unidad: "unidad",  precioReferencial: 8,   stockSugerido: 30 },
    { nombre: "Postes de eucalipto para parrón",  categoria: "Herramienta", unidad: "unidad",  precioReferencial: 12,  stockSugerido: 15 },
    { nombre: "Alambre galvanizado # 12",         categoria: "Herramienta", unidad: "rollo",   precioReferencial: 85,  stockSugerido: 1  }
  ],
  "tomate de arbol": [
    { nombre: "Plantón de tomate de árbol (sachatomate)", categoria: "Plantón",     unidad: "unidad", precioReferencial: 9, stockSugerido: 25 },
    { nombre: "Bioestimulante de floración",               categoria: "Bioinsumo",   unidad: "L",      precioReferencial: 30, stockSugerido: 3 }
  ],
  aguaymanto: [
    { nombre: "Plantón de aguaymanto",                  categoria: "Plantón",     unidad: "unidad", precioReferencial: 5,   stockSugerido: 60 },
    { nombre: "Tutorado y malla de soporte",            categoria: "Herramienta", unidad: "paquete", precioReferencial: 28, stockSugerido: 4 }
  ],
  tuna: [
    { nombre: "Penca-semilla de tuna",         categoria: "Plantón",   unidad: "unidad", precioReferencial: 2,  stockSugerido: 80 },
    { nombre: "Cochinilla del carmín (cría)",  categoria: "Bioinsumo", unidad: "g",      precioReferencial: 0.5, stockSugerido: 200 }
  ],
  capuli: [
    { nombre: "Plantón de capulí",       categoria: "Plantón",      unidad: "unidad", precioReferencial: 7, stockSugerido: 25 },
    { nombre: "Trampas para moscas de la fruta", categoria: "Protección", unidad: "unidad", precioReferencial: 6, stockSugerido: 30 }
  ],

  // ===== HORTALIZAS =====
  cebolla: [
    { nombre: "Semilla de cebolla roja arequipeña", categoria: "Semilla",    unidad: "sobre", precioReferencial: 14, stockSugerido: 5 },
    { nombre: "Fungicida para mildiu de cebolla",   categoria: "Protección", unidad: "L",     precioReferencial: 31, stockSugerido: 2 }
  ],
  zanahoria: [
    { nombre: "Semilla de zanahoria",            categoria: "Semilla",      unidad: "sobre", precioReferencial: 12,  stockSugerido: 6 },
    { nombre: "Fertilizante alto en potasio",    categoria: "Fertilizante", unidad: "kg",    precioReferencial: 7.5, stockSugerido: 20 }
  ]
};

const porAlertaKeyword = {
  helad: [
    { nombre: "Manta térmica agrícola",          categoria: "Protección climática", unidad: "rollo", precioReferencial: 75, stockSugerido: 2 },
    { nombre: "Bioestimulante anti-estrés",      categoria: "Bioinsumo",            unidad: "L",     precioReferencial: 28, stockSugerido: 4 },
    { nombre: "Quemadores anti-heladas (parafina)", categoria: "Protección climática", unidad: "unidad", precioReferencial: 18, stockSugerido: 10 }
  ],
  lluv: [
    { nombre: "Fungicida preventivo",        categoria: "Protección",    unidad: "L",      precioReferencial: 32,  stockSugerido: 3 },
    { nombre: "Bomba de achique para parcela", categoria: "Herramienta", unidad: "unidad", precioReferencial: 180, stockSugerido: 1 }
  ],
  graniz: [
    { nombre: "Malla antigranizo 4x50 m",   categoria: "Protección climática", unidad: "rollo", precioReferencial: 95, stockSugerido: 1 },
    { nombre: "Estacas y postes de soporte", categoria: "Herramienta",         unidad: "paquete", precioReferencial: 36, stockSugerido: 3 }
  ],
  sequ: [
    { nombre: "Cinta de riego por goteo 100 m", categoria: "Riego", unidad: "rollo",  precioReferencial: 55,  stockSugerido: 2 },
    { nombre: "Tanque de almacenamiento 1000 L", categoria: "Riego", unidad: "unidad", precioReferencial: 240, stockSugerido: 1 },
    { nombre: "Filtro de malla para riego",      categoria: "Riego", unidad: "unidad", precioReferencial: 45,  stockSugerido: 2 }
  ],
  "ola de calor": [
    { nombre: "Malla raschel 50% sombra",  categoria: "Protección climática", unidad: "rollo", precioReferencial: 120, stockSugerido: 1 },
    { nombre: "Acolchado de paja para suelo", categoria: "Protección",       unidad: "paquete", precioReferencial: 18, stockSugerido: 5 }
  ]
};

function sinDuplicados(input) {
  const seen = new Set();
  const out = [];
  for (const p of input) {
    const k = p.nombre.toLowerCase();
    if (seen.has(k)) continue;
    seen.add(k);
    out.push(p);
  }
  return out;
}

function normalizeKey(s) {
  return s
    .trim()
    .toLowerCase()
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "");
}

function sugeridosPorCultivo(cultivo) {
  const key = normalizeKey(cultivo || "");
  const list = [...base];
  const direct = porCultivo[key];
  if (direct) {
    list.push(...direct);
  } else {
    for (const [k, v] of Object.entries(porCultivo)) {
      const nk = normalizeKey(k);
      if (key && (key.includes(nk) || nk.includes(key))) list.push(...v);
    }
  }
  return sinDuplicados(list);
}

function sugeridosPorAlertas(mensajes) {
  const out = [];
  for (const raw of mensajes || []) {
    if (typeof raw !== "string") continue;
    const m = normalizeKey(raw);
    for (const [kw, items] of Object.entries(porAlertaKeyword)) {
      if (m.includes(kw)) out.push(...items);
    }
  }
  return sinDuplicados(out);
}

function listarCatalogoCompleto() {
  return sinDuplicados([
    ...base,
    ...Object.values(porCultivo).flat(),
    ...Object.values(porAlertaKeyword).flat()
  ]);
}

module.exports = { sugeridosPorCultivo, sugeridosPorAlertas, listarCatalogoCompleto };
