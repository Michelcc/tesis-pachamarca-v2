"use strict";

const express = require("express");
const axios = require("axios");
const apiSvc = require("../services/api");
const localdb = require("../data/localdb");
const ia = require("../services/ia");
const { sugeridosPorCultivo } = require("../services/productosCatalogo");
const { requireAuth } = require("../middleware/auth");

const router = express.Router();

router.use(requireAuth);

router.get("/", (req, res) => {
  res.render("recomendacion", {
    titulo: "Recomendacion de cultivo",
    form: { lat: "-12.35", lng: "-75.18", altitud: "3200", mes: String(new Date().getMonth() + 1), precip: "", tmin: "", tmax: "" },
    resultado: null,
    source: null
  });
});

// Endpoint que recibe lat/lng del navegador y devuelve altitud + clima estimados.
router.get("/auto", async (req, res) => {
  const lat = Number(req.query.lat);
  const lng = Number(req.query.lng);
  if (Number.isNaN(lat) || Number.isNaN(lng)) {
    return res.status(400).json({ error: "lat/lng invalidos" });
  }

  let altitud = null;
  let fuenteAltitud = "estimada";
  try {
    const r = await axios.get("https://api.open-elevation.com/api/v1/lookup", {
      params: { locations: `${lat},${lng}` },
      timeout: 4500
    });
    altitud = r.data?.results?.[0]?.elevation;
    if (altitud != null) fuenteAltitud = "open-elevation";
  } catch (_e) {
    /* sin red, usaremos estimacion */
  }
  if (altitud == null) altitud = ia.estimarAltitudPeru(lat, lng);

  const pron = ia.pronostico7Dias(lat, lng);
  const hoy = pron.dias[0];

  const avgProb = pron.dias.reduce((s, d) => s + d.prob_precipitacion, 0) / pron.dias.length;
  const precipSemanal = Math.round(avgProb * 7 * 5);

  res.json({
    lat,
    lng,
    altitud_msnm: Math.round(altitud),
    fuente_altitud: fuenteAltitud,
    mes: new Date().getMonth() + 1,
    temp_min_c: hoy.temp_min_c,
    temp_max_c: hoy.temp_max_c,
    precipitacion_mm_semana: precipSemanal,
    pronostico: pron
  });
});

router.post("/consultar", async (req, res, next) => {
  try {
    const num = (v) => Number(String(v ?? "").replace(",", "."));
    const form = {
      lat: req.body.lat,
      lng: req.body.lng,
      altitud: req.body.altitud,
      mes: req.body.mes,
      precip: req.body.precip,
      tmin: req.body.tmin,
      tmax: req.body.tmax
    };
    const payload = {
      lat: num(req.body.lat),
      lng: num(req.body.lng),
      altitud_msnm: num(req.body.altitud)
    };
    if (req.body.mes) payload.mes = Number(req.body.mes);
    if (req.body.precip) payload.precipitacion_mm_semana = num(req.body.precip);
    if (req.body.tmin) payload.temp_min_c = num(req.body.tmin);
    if (req.body.tmax) payload.temp_max_c = num(req.body.tmax);
    payload.top = Math.max(3, Math.min(10, Number(req.body.top) || 5));

    const r = await apiSvc.prediccionCultivo(req, payload);
    if (r.data && !r.data.top && Array.isArray(r.data.top3)) {
      r.data.top = r.data.top3;
    }
    res.render("recomendacion", {
      titulo: "Recomendacion de cultivo",
      form,
      resultado: r.data,
      source: r.source
    });
  } catch (err) {
    next(err);
  }
});

router.post("/sugeridos", (req, res) => {
  const cultivo = String(req.body.cultivo || "").trim();
  if (!cultivo) {
    req.flash("error", "Primero realiza una consulta para obtener el cultivo top.");
    return res.redirect("/recomendacion");
  }
  const sugeridos = sugeridosPorCultivo(cultivo);
  for (const p of sugeridos) {
    localdb.insertProducto({
      nombre: p.nombre,
      categoria: p.categoria,
      precio: p.precioReferencial,
      unidad: p.unidad,
      stock: p.stockSugerido
    });
  }
  req.flash("success", `Se agregaron ${sugeridos.length} producto(s) sugerido(s) para '${cultivo}'.`);
  res.redirect("/productos");
});

module.exports = router;
