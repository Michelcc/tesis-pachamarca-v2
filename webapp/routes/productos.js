"use strict";

const express = require("express");
const localdb = require("../data/localdb");
const { requireAuth } = require("../middleware/auth");

const router = express.Router();

router.use(requireAuth);

router.get("/", (req, res) => {
  const items = localdb.listProductos();
  res.render("productos", { titulo: "Productos", items });
});

router.post("/nuevo", (req, res) => {
  const nombre = String(req.body.nombre || "").trim();
  const categoria = String(req.body.categoria || "Insumo").trim();
  const unidad = String(req.body.unidad || "kg").trim();
  const precio = Number(String(req.body.precio || "0").replace(",", "."));
  const stock = Number(String(req.body.stock || "0").replace(",", "."));
  if (!nombre) {
    req.flash("error", "El nombre es obligatorio.");
    return res.redirect("/productos");
  }
  if (Number.isNaN(precio) || precio < 0 || Number.isNaN(stock) || stock < 0) {
    req.flash("error", "Precio y stock deben ser numeros >= 0.");
    return res.redirect("/productos");
  }
  localdb.insertProducto({ nombre, categoria, precio, unidad, stock });
  req.flash("success", `Producto '${nombre}' agregado.`);
  res.redirect("/productos");
});

router.post("/:id/toggle", (req, res) => {
  const id = Number(req.params.id);
  const disponible = String(req.body.disponible || "0") === "1";
  localdb.toggleDisponible(id, disponible);
  res.redirect("/productos");
});

module.exports = router;
