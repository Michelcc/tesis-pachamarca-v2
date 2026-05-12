"use strict";

function requireAuth(req, res, next) {
  if (!req.session.token) {
    req.flash("error", "Debes iniciar sesion primero.");
    return res.redirect("/login");
  }
  next();
}

function requireAdmin(req, res, next) {
  if (!req.session.token) {
    req.flash("error", "Debes iniciar sesion primero.");
    return res.redirect("/login");
  }
  if (req.session.user?.username !== "admin") {
    req.flash("error", "Acceso restringido: solo el usuario admin puede ingresar al panel.");
    return res.redirect("/");
  }
  next();
}

module.exports = { requireAuth, requireAdmin };
