# Coloquio Internacional Orinoquía 2026 — sitio web

Página de una sola pieza (todo dentro de `index.html`: textos, estilos, fuentes,
imágenes y logos van embebidos, no necesita internet ni archivos externos).

## Archivos

- `index.html` — la página del evento (este es el sitio).
- `streamlit_app.py` — app para publicar la página dentro de Streamlit.
- `requirements.txt` — dependencia de Streamlit.
- `.gitignore` — archivos que Git debe ignorar.

---

## Opción A — Publicar con GitHub Pages (recomendado para un sitio como este)

1. Crea un repositorio nuevo en GitHub (por ejemplo `orinoquia-2026`).
2. Sube estos archivos al repositorio. Desde tu computador:

   ```bash
   git init
   git add index.html streamlit_app.py requirements.txt README.md .gitignore
   git commit -m "Sitio Coloquio Internacional Orinoquía 2026"
   git branch -M main
   git remote add origin https://github.com/TU_USUARIO/orinoquia-2026.git
   git push -u origin main
   ```

   (O simplemente arrastra los archivos con el botón **Add file → Upload files** en GitHub.)

3. En el repo ve a **Settings → Pages**.
4. En **Source** elige **Deploy from a branch**, rama `main`, carpeta `/ (root)`, y **Save**.
5. Espera 1–2 minutos. Tu sitio quedará en:
   `https://TU_USUARIO.github.io/orinoquia-2026/`

Como el archivo ya se llama `index.html`, GitHub Pages lo toma como página principal automáticamente.

---

## Opción B — Publicar con Streamlit Community Cloud

Streamlit necesita que el proyecto esté primero en GitHub (haz la Opción A hasta el push).

1. Entra a https://share.streamlit.io e inicia sesión con tu cuenta de GitHub.
2. **Create app → Deploy a public app from GitHub**.
3. Selecciona tu repositorio, la rama `main` y el archivo principal `streamlit_app.py`.
4. **Deploy**. En un par de minutos tendrás una URL tipo
   `https://TU_USUARIO-orinoquia-2026.streamlit.app`.

Si en pantallas angostas la página se corta, abre `streamlit_app.py` y sube el
número de la variable `ALTURA` (por ejemplo a `6800`).

---

## Nota importante sobre el formulario de inscripción

Hoy el formulario guarda cada inscripción en el navegador de quien la llena
(almacenamiento local), **no** llega a un correo ni a una base de datos central.
Sirve para probar, pero si vas a recibir inscripciones de verdad conviene
conectarlo a un servicio (Google Forms, Formspree, Google Sheets, etc.).
Puedo ayudarte a conectarlo cuando quieras.
