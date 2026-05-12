# Anteproyecto / proyecto de investigación (Word, Universidad Continental)

## Generar el .docx completo

```powershell
cd docs\anteproyecto
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python generate_docx.py
```

Salida por defecto: `output/anteproyecto_completo.docx`.

- Si existen **Pillow** y `recursos/figuras/generate_figuras.py`, se intentan figuras con diagramas; si no, se crean PNG de respaldo (color sólido) automáticamente.
- **Plantilla vacía** (márgenes y estilos UC): `python export_template_uc.py` → `recursos/template_uc.docx`.

Tras abrir el documento en Microsoft Word, **actualice los campos** del índice (clic derecho en el TOC → *Actualizar campo*) para generar el índice general y los índices de tablas/figuras.
