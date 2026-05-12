"use strict";

const express = require("express");
const apiSvc = require("../services/api");
const { requireAuth } = require("../middleware/auth");

const router = express.Router();

router.get("/", (req, res) => {
  if (!req.session.token) return res.redirect("/login");
  res.redirect(req.session.user?.username === "admin" ? "/admin" : "/home");
});

router.get("/login", (req, res) => {
  if (req.session.token) {
    return res.redirect(req.session.user?.username === "admin" ? "/admin" : "/home");
  }
  res.render("login", {
    titulo: "Iniciar sesion",
    apiUrl: req.session.apiBaseUrl || apiSvc.defaultApiBaseUrl(),
    defaultUrl: apiSvc.defaultApiBaseUrl()
  });
});

router.post("/login", async (req, res) => {
  try {
    const username = String(req.body.username || "").trim();
    const password = String(req.body.password || "");
    const customUrl = String(req.body.apiUrl || "").trim();

    if (customUrl) {
      try {
        const u = new URL(customUrl);
        if (u.protocol !== "http:" && u.protocol !== "https:") throw new Error();
        req.session.apiBaseUrl = customUrl;
      } catch {
        req.flash("error", "URL invalida (usa http:// o https://)");
        return res.redirect("/login");
      }
    }

    const { token, source } = await apiSvc.login(req, username, password);
    req.session.token = token;
    req.session.user = { username: username.toLowerCase() };
    req.session.authSource = source;

    if (source === "local") {
      req.flash("info", "Sesion iniciada con motor de autenticacion LOCAL (backend FastAPI no disponible).");
    }
    if (req.session.user.username === "admin") return res.redirect("/admin");
    res.redirect("/home");
  } catch (err) {
    const msg = err.response?.data?.detail || err.message || "No se pudo iniciar sesion.";
    req.flash("error", typeof msg === "string" ? msg : "No se pudo iniciar sesion.");
    res.redirect("/login");
  }
});

router.post("/register", async (req, res) => {
  try {
    const username = String(req.body.username || "").trim();
    const password = String(req.body.password || "");
    const customUrl = String(req.body.apiUrl || "").trim();
    if (customUrl) req.session.apiBaseUrl = customUrl;

    const { source } = await apiSvc.register(req, username, password);
    if (source === "local") {
      req.flash("success", `Cuenta '${username}' creada en base LOCAL. Ya puedes iniciar sesion.`);
    } else {
      req.flash("success", `Cuenta '${username}' creada. Ya puedes iniciar sesion.`);
    }
    res.redirect("/login");
  } catch (err) {
    const msg = err.response?.data?.detail || err.message || "No se pudo registrar.";
    req.flash("error", typeof msg === "string" ? msg : "No se pudo registrar.");
    res.redirect("/login");
  }
});

router.post("/api-url", (req, res) => {
  const action = String(req.body.action || "save");
  const url = String(req.body.apiUrl || "").trim();
  if (action === "reset") {
    delete req.session.apiBaseUrl;
    req.flash("success", "URL restaurada al servidor por defecto.");
    return res.redirect("/login");
  }
  if (action === "usb") {
    req.session.apiBaseUrl = "http://127.0.0.1:8000";
    req.flash("success", "URL fijada a http://127.0.0.1:8000 (USB / local).");
    return res.redirect("/login");
  }
  try {
    const u = new URL(url);
    if (u.protocol !== "http:" && u.protocol !== "https:") throw new Error();
    req.session.apiBaseUrl = url;
    req.flash("success", `URL guardada: ${url}`);
  } catch {
    req.flash("error", "URL invalida (usa http:// o https://).");
  }
  res.redirect("/login");
});

router.post("/logout", (req, res) => {
  req.session.destroy(() => res.redirect("/login"));
});

router.get("/home", requireAuth, async (req, res) => {
  const h = await apiSvc.health(req);
  const health = h.source === "remote"
    ? `API remota: ${h.status} (${h.url})`
    : `Modo OFFLINE: motor IA local activo. URL configurada: ${h.url}`;
  res.render("home", { titulo: "Inicio", health, source: h.source });
});

module.exports = router;
