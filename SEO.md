# SEO – BIF Tienda de Bienestar

Última revisión: 7 de noviembre de 2026.

## Cómo está hecha la tienda
- Shopify (plan Basic), tema Horizon con secciones propias `bif-*`.
- Dominio principal: `tiendadebienestarbif.myshopify.com` (HTTPS activo, sin dominio propio).
- Un solo idioma (español), así que no hace falta hreflang.
- La tienda no tiene contraseña, así que Google puede entrar.
- Shopify crea solo `robots.txt` y `sitemap.xml`, y bloquea por defecto el carrito, el pago, la cuenta, el admin y la búsqueda. No hace falta personalizarlo.

## Cambios en el tema (versión "BIF Bienestar v19 (SEO)")
| Archivo | Cambio |
|---|---|
| `snippets/meta-tags.liquid` | Título y descripción de la portada, color de marca, Open Graph en español (`es_CO`), imagen por defecto para compartir (logo), `twitter:image`, títulos sin la marca repetida, textos "Página N" en español y `noindex, follow` en páginas filtradas por etiqueta y en la búsqueda. |
| `snippets/bif-seo.liquid` (nuevo) | JSON-LD: Organization (todas las páginas), WebSite con buscador (portada) y BreadcrumbList (productos, colecciones, blog, artículos y páginas). Product y Article ya los genera el tema. |
| `layout/theme.liquid` | Fuente con `preconnect`, `bif-styles.css` cargado desde el `<head>` y renderizado de `bif-seo`. |
| `assets/bif-styles.css` | Se quitó el `@import` de la fuente, que bloqueaba la carga. |
| `sections/bif-hero.liquid` | La foto de fondo (2400 px) ya no se descarga cuando el efecto vidrio la oculta. |

## Cambios en el contenido (ya en vivo)
- Marca (vendor) real en 10 productos que decían "Mi tienda": Plenitud Orgánica, Jaquin de Francia, Laboratorio Homeopático Alemán y Heel.
- Título SEO más corto para Colagoquin.
- Título y descripción SEO para los 20 artículos antiguos del blog, el blog "noticias", Políticas de privacidad y Términos y condiciones.
- Descripción de Nutrición deportiva corregida (no hay proteína en la tienda).
- Colección "Página de inicio" (`frontpage`) oculta de Google y del sitemap (`seo.hidden`).

## Pendiente
- Verificar en vivo (robots, sitemap, etiquetas) desde el entorno `tienda-de-dropshipping`, que sí tiene acceso a la tienda.
- Marca real de 9 productos que siguen como "Mi tienda".
- Enlaces reales de Instagram y TikTok (hoy el pie de página apunta a instagram.com y tiktok.com genéricos).

## Decisiones
- La v19 está publicada y tiene la etiqueta de verificación de Google Search Console.
- BIF es solo tienda online (no atiende en persona): no se usa LocalBusiness ni Perfil de Empresa en Google. El schema Organization solo indica la ciudad (Cali) y que se envía a toda Colombia.


## 25-dic-2026
- 8 colecciones por necesidad con título, descripción SEO y texto propio (antes eran filtros que Google no muestra).
- 8 artículos nuevos con fuentes oficiales; cada producto enlaza artículos y cada artículo enlaza su categoría.
- v34: título de la portada "Homeopáticos, vitaminas y suplementos en Colombia | BIF"; /blogs/noticias apunta (canonical) a /pages/blog-de-bienestar.
- Descripción SEO de Colagoquin y descripción de Nutrición deportiva corregidas.
