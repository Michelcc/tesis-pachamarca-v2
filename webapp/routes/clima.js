"use strict";

const express = require("express");
const apiSvc = require("../services/api");
const localdb = require("../data/localdb");
const { sugeridosPorAlertas } = require("../services/productosCatalogo");
const { requireAuth } = require("../middleware/auth");

const router = express.Router();

router.use(requireAuth);

router.get("/", async (req, res) => {
  const owner = req.session.user?.username || "anonimo";
  const a = await apiSvc.alertasRecientes(req, owner);
  res.render("clima", {
    titulo: "Clima y alertas",
    lat: "-12.3500",
    lng: "-75.1800",
    pronostico: null,
    pronosticoSource: null,
    alertas: a.items,
    alertasSource: a.source,
    sugeridosPorAlertas
  });
});

router.post("/pronostico", async (req, res, next) => {
  try {
    const owner = req.session.user?.username || "anonimo";
    const lat = Number(String(req.body.lat || "").replace(",", "."));
    const lng = Number(String(req.body.lng || "").replace(",", "."));
    if (Number.isNaN(lat) || Number.isNaN(lng)) {
      req.flash("error", "Latitud o longitud invalidas.");
      return res.redirect("/clima");
    }
    const r = await apiSvc.climaPronostico(req, lat, lng);
    const a = await apiSvc.alertasRecientes(req, owner);
    res.render("clima", {
      titulo: "Clima y alertas",
      lat: String(lat),
      lng: String(lng),
      pronostico: r.data,
      pronosticoSource: r.source,
      alertas: a.items,
      alertasSource: a.source,
      sugeridosPorAlertas
    });
  } catch (err) {
    next(err);
  }
});

router.post("/evaluar", async (req, res, next) => {
  try {
    const owner = req.session.user?.username || "anonimo";
    const payload = {
      lat: Number(req.body.lat),
      lng: Number(req.body.lng),
      temp_min_proximas_24h: Number(req.body.tmin),
      prob_precipitacion: Number(req.body.prob)
    };
    const { source } = await apiSvc.evaluarAlertas(req, payload, owner);
    req.flash("success", `Evaluacion registrada (motor ${source}). Revisa el historial.`);
    res.redirect("/clima");
  } catch (err) {
    next(err);
  }
});

router.post("/sugeridos", (req, res) => {
  const mensajes = Array.isArray(req.body.mensajes)
    ? req.body.mensajes
    : String(req.body.mensajes || "")
        .split("|")
        .map((s) => s.trim())
        .filter(Boolean);
  const sugeridos = sugeridosPorAlertas(mensajes);
  for (const p of sugeridos) {
    localdb.insertProducto({
      nombre: p.nombre,
      categoria: p.categoria,
      precio: p.precioReferencial,
      unidad: p.unidad,
      stock: p.stockSugerido
    });
  }
  req.flash("success", `Se agregaron ${sugeridos.length} producto(s) sugerido(s) al inventario.`);
  res.redirect("/clima");
});

module.exports = router;
