"use strict";

const express = require("express");
const { apiClient } = require("../services/api");
const localdb = require("../data/localdb");
const { requireAdmin } = require("../middleware/auth");

const router = express.Router();

router.use(requireAdmin);

const CLIMA_CONFIG = { temp_min_critica: -2, prob_lluvia_critica: 0.85 };
let catalogoLocal = [
  { id: 1, nombre: "Semilla certificada de papa", categoria: "Semilla", unidad: "kg", precio: 4.8 },
  { id: 2, nombre: "Fertilizante NPK", categoria: "Fertilizante", unidad: "kg", precio: 6.2 },
  { id: 3, nombre: "Bioestimulante anti-estres", categoria: "Bioinsumo", unidad: "L", precio: 28 }
];
let catalogoNextId = 100;

async function cargarDatos(req) {
  const api = apiClient(req);
  try {
    const [s, u, c, cfg] = await Promise.all([
      api.get("/admin/api/stats"),
      api.get("/admin/api/users"),
      api.get("/admin/api/catalogo-productos"),
      api.get("/admin/api/config-clima")
    ]);
    return {
      stats: s.data,
      users: u.data.items || [],
      catalog: c.data.items || [],
      clima: cfg.data,
      source: "remote"
    };
  } catch (err) {
    const usuarios = localdb.listarUsuariosLocal();
    return {
      stats: {
        usuarios_registrados: usuarios.length,
        activos_estimados: 1,
        ventana_activos_min: 10,
        usuarios_recientes: usuarios.slice(-5)
      },
      users: usuarios,
      catalog: catalogoLocal,
      clima: { ...CLIMA_CONFIG },
      source: "local",
      errorRemote: err.message
    };
  }
}

router.get("/", async (req, res, next) => {
  try {
    const data = await cargarDatos(req);
    if (data.source === "local") {
      req.flash("info", "Modo OFFLINE: panel admin usando base local (backend no disponible).");
    }
    res.render("admin", { titulo: "Panel Administrador", ...data });
  } catch (err) {
    next(err);
  }
});

router.post("/usuarios/crear", async (req, res, next) => {
  try {
    const username = String(req.body.username || "").trim();
    const password = String(req.body.password || "");
    try {
      await apiClient(req).post("/admin/api/users", { username, password });
    } catch {
      if (localdb.getUsuarioLocal(username)) {
        req.flash("error", `El usuario '${username}' ya existe (local).`);
        return res.redirect("/admin");
      }
      localdb.crearUsuarioLocal(username, password);
    }
    req.flash("success", `Usuario '${username}' creado.`);
    res.redirect("/admin");
  } catch (err) {
    next(err);
  }
});

router.post("/usuarios/password", async (req, res, next) => {
  try {
    const username = String(req.body.username || "").trim();
    const password = String(req.body.password || "");
    try {
      await apiClient(req).put(`/admin/api/users/${encodeURIComponent(username)}/password`, { password });
    } catch {
      localdb.actualizarPasswordLocal(username, password);
    }
    req.flash("success", `Password actualizado para '${username}'.`);
    res.redirect("/admin");
  } catch (err) {
    next(err);
  }
});

router.post("/usuarios/eliminar", async (req, res, next) => {
  try {
    const username = String(req.body.username || "").trim();
    if (username.toLowerCase() === "admin") {
      req.flash("error", "No se puede eliminar al usuario 'admin'.");
      return res.redirect("/admin");
    }
    try {
      await apiClient(req).delete(`/admin/api/users/${encodeURIComponent(username)}`);
    } catch {
      localdb.eliminarUsuarioLocal(username);
    }
    req.flash("success", `Usuario '${username}' eliminado.`);
    res.redirect("/admin");
  } catch (err) {
    next(err);
  }
});

router.post("/catalogo/agregar", async (req, res, next) => {
  try {
    const body = {
      nombre: String(req.body.nombre || "").trim(),
      categoria: String(req.body.categoria || "Insumo").trim(),
      unidad: String(req.body.unidad || "kg").trim(),
      precio: Number(String(req.body.precio || "0").replace(",", "."))
    };
    try {
      await apiClient(req).post("/admin/api/catalogo-productos", body);
    } catch {
      catalogoLocal.push({ id: catalogoNextId++, ...body });
    }
    req.flash("success", `Producto '${body.nombre}' agregado al catalogo.`);
    res.redirect("/admin");
  } catch (err) {
    next(err);
  }
});

router.post("/config-clima", async (req, res, next) => {
  try {
    const body = {
      temp_min_critica: Number(req.body.temp_min_critica),
      prob_lluvia_critica: Number(req.body.prob_lluvia_critica)
    };
    try {
      await apiClient(req).put("/admin/api/config-clima", body);
    } catch {
      CLIMA_CONFIG.temp_min_critica = body.temp_min_critica;
      CLIMA_CONFIG.prob_lluvia_critica = body.prob_lluvia_critica;
    }
    req.flash("success", "Configuracion de clima actualizada.");
    res.redirect("/admin");
  } catch (err) {
    next(err);
  }
});

module.exports = router;
