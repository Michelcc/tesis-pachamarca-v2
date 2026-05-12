"use strict";

require("dotenv").config();

const path = require("path");
const express = require("express");
const session = require("express-session");
const flash = require("connect-flash");
const morgan = require("morgan");

const { ensureSchema } = require("./data/localdb");

const indexRouter = require("./routes/index");
const parcelasRouter = require("./routes/parcelas");
const climaRouter = require("./routes/clima");
const recomendacionRouter = require("./routes/recomendacion");
const productosRouter = require("./routes/productos");
const adminRouter = require("./routes/admin");

const PORT = Number(process.env.PORT) || 3000;

ensureSchema();

const app = express();

app.set("views", path.join(__dirname, "views"));
app.set("view engine", "pug");

app.use(morgan("dev"));
app.use(express.urlencoded({ extended: true }));
app.use(express.json());
app.use(express.static(path.join(__dirname, "public")));

app.use(
  session({
    secret: process.env.SESSION_SECRET || "agro-pachamarca-dev-secret",
    resave: false,
    saveUninitialized: false,
    cookie: { httpOnly: true, sameSite: "lax", maxAge: 1000 * 60 * 60 * 8 }
  })
);

app.use(flash());

app.use((req, res, next) => {
  res.locals.user = req.session.user || null;
  res.locals.isAdmin = req.session.user?.username === "admin";
  res.locals.apiBaseUrl = req.session.apiBaseUrl || process.env.API_BASE_URL || "https://agro-pachamarca-api.onrender.com";
  res.locals.flash = {
    info: req.flash("info"),
    error: req.flash("error"),
    success: req.flash("success")
  };
  next();
});

app.use("/", indexRouter);
app.use("/parcelas", parcelasRouter);
app.use("/clima", climaRouter);
app.use("/recomendacion", recomendacionRouter);
app.use("/productos", productosRouter);
app.use("/admin", adminRouter);

app.use((req, res) => {
  res.status(404).render("error", {
    titulo: "404",
    mensaje: "La pagina solicitada no existe.",
    detalle: req.originalUrl
  });
});

app.use((err, req, res, _next) => {
  console.error("[error]", err);
  const status = err.response?.status || err.status || 500;
  const detalle = err.response?.data?.detail || err.response?.data || err.message;
  res.status(status).render("error", {
    titulo: `Error ${status}`,
    mensaje: "Ocurrio un problema procesando la peticion.",
    detalle: typeof detalle === "string" ? detalle : JSON.stringify(detalle, null, 2)
  });
});

app.listen(PORT, () => {
  console.log(`[webapp] Agro Pachamarca corriendo en http://localhost:${PORT}`);
  console.log(`[webapp] API backend por defecto: ${process.env.API_BASE_URL || "https://agro-pachamarca-api.onrender.com"}`);
});
