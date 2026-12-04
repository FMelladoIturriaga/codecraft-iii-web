# CodeCraft III · página de descarga

Página pública donde los jugadores bajan el instalador de CodeCraft III. Es de Asterx Studios.

- `sitio/` es la página tal como se publica (HTML, imágenes y la fuente de Minecraft).
- `.github/workflows/pagina.yml` la publica en GitHub Pages cada vez que cambia algo en `sitio/` en `main`.
- `herramientas/mc_a_ttf.py` genera `sitio/fuentes/minecraft.woff2` desde el `client.jar` de Minecraft 26.3.
- `herramientas/capturas.js` saca capturas de PC y celular con Playwright.

## Publicarla por primera vez

1. Settings → General → Danger Zone → Change visibility → **Public**.
2. Settings → Pages → Source: **GitHub Actions**.
3. Actions → "Publicar página" → Run workflow.

Queda en `https://fmelladoiturriaga.github.io/codecraft-iii-web/`.

## Pendiente

- Link real del botón "Descargar instalador" (cuando exista el primer release del instalador).
- Link de invitación al Discord.
