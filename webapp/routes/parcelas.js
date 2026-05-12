"use strict";

const express = require("express");
const { apiClient } = require("../services/api");
const localdb = require("../data/localdb");
const { requireAuth } = require("../middleware/auth");

const router = express.Router();

router.use(requireAuth);

router.get("/", (req, res) => {
  const items = localdb.listParcelas();
  res.render("parcelas", {
    titulo: "Parcelas",
    items,
    centro: { lat: -12.35, lng: -75.18 }
  });
});

router.get("/nueva", (req, res) => {
  const lat = req.query.lat ? Number(req.query.lat) : -12.35;
  const lng = req.query.lng ? Number(req.query.lng) : -75.18;
  res.render("nueva-parcela", { titulo: "Nueva parcela", lat, lng });
});

router.post("/nueva", (req, res) => {
  const nombre = String(req.body.nombre || "").trim();
  const lat = Number(String(req.body.lat || "").replace(",", "."));
  const lng = Number(String(req.body.lng || "").replace(",", "."));
  const altRaw = String(req.body.altitud || "").trim();
  const cultivo = String(req.body.cultivo || "").trim();

  if (!nombre) {
    req.flash("error", "El nombre es obligatorio.");
    return res.redirect("/parcelas/nueva");
  }
  if (Number.isNaN(lat) || Number.isNaN(lng)) {
    req.flash("error", "Latitud o longitud invalidas.");
    return res.redirect("/parcelas/nueva");
  }

  localdb.insertLocalAndEnqueue({
    nombre,
    lat,
    lng,
    altitudMsnm: altRaw ? Number(altRaw.replace(",", ".")) : undefined,
    cultivoActual: cultivo || undefined
  });
  req.flash("success", `Parcela '${nombre}' guardada localmente y en cola para sincronizar.`);
  res.redirect("/parcelas");
});

router.post("/sincronizar", async (req, res, next) => {
  try {
    const n = await localdb.sincronizarOutbox(apiClient(req));
    req.flash("success", `Sincronizados: ${n} registro(s).`);
    res.redirect("/parcelas");
  } catch (err) {
    next(err);
  }
});

module.exports = router;
