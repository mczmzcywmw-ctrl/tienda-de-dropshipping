# ESTADO – BIF Tienda de Bienestar

- Tienda: tiendadebienestarbif.myshopify.com (antes 1aph76-s1)
- Tema de trabajo: "BIF Bienestar" (copia de Horizon, id 154998440134, NO publicado)
- Código del tema: carpeta `theme/` (solo archivos propios `bif-*` y JSON de portada / grupos)
- Color de marca: #477E33 · Fuentes: Fraunces (títulos) + Inter
- Secciones: bif-anuncio, bif-header, bif-hero, bif-beneficios, bif-categorias, bif-productos, bif-confianza, bif-blog, bif-footer
- Menús creados: `menu-bif` (encabezado), `servicio-al-cliente` (pie)
- Páginas creadas (con texto provisional): acerca-de-nosotros, politicas-de-privacidad, terminos-y-condiciones
- Pendiente del usuario: textos de las páginas legales/acerca de, enlaces de Instagram y TikTok, logo, crear colecciones por categoría

## 18-dic-2026
- Productos nuevos en BORRADOR (falta precio): Traumeel S, Neurexan, Calmessens, Atopeel's S Ultraprotect Sun SPF 50+, Time Max, Fórmula COLO26. Fotos en imagenes/productos/. Healthy Sports 60 cápsulas: falta saber qué es.
- Quitadas frases tipo "estudios dicen" en 3 productos y 9 artículos.
- Página nueva /pages/compra-segura (pagos con Mercado Pago), en menús de pie de página.
- Tema v24 (pago seguro) 158173724870: recuadro "Pago 100% seguro con Mercado Pago" en bif-compra. Falta que se publique.

### 18-dic – Diseño sobrio (v25, sin publicar)
- Tema "BIF Bienestar v25 (diseño sobrio)" (158175461574): sin flechas, sin vidrio, sin animaciones al bajar, sin textos pequeños sobre títulos ni números decorativos, sin cinta de palabras gigantes ni sección "3 pasos".
- Encabezado blanco de lado a lado; portada verde sólida con 4 productos reales; botones y campos rectos (8px); pie sin logos de PayPal (se paga con Mercado Pago).
- Falta que el usuario lo publique.

### 18-dic – Inicio nuevo (v26, sin publicar)
- El usuario publicó v25. Se duplicó a v26 "BIF Bienestar v26 (inicio nuevo)" (158176673990).
- Nueva sección `bif-portada`: texto + botones + 3 garantías a un lado, foto real de la sede al otro (fondo crema). Reemplaza a `bif-hero` en el inicio.
- Aliados con logos (Heel, LHA, Jaquin de Francia, Nutrabiotics, HLG, Healthy Sports), en franja compacta justo debajo de la portada. Logos en `imagenes/aliados/` y en Archivos de Shopify (`aliado-*.png`).
- Menos espacio entre secciones; la historia del inicio va sin foto (texto y fechas lado a lado).
- Publicados: Calmessens $109.990, Neurexan $85.990, Traumeel S $98.990, Atopeel's Ultraprotect Sun $134.990.
- Time Max y Fórmula COLO26 quedan en BORRADOR por decisión del usuario (sin precio todavía). No publicarlos hasta que lo pida.

### 19-dic – Devoluciones y avisos de Search Console
- Página nueva "Cambios y devoluciones" (/pages/cambios-y-devoluciones, plantilla legal), en los menús del pie. Regla: no hay devolución por arrepentimiento (Ley 1480 art. 47); sí si llega dañado, abierto, vencido o equivocado.
- No se pudo crear la "Política de reembolso" de Shopify (falta permiso write_legal_policies).
- v27 "BIF Bienestar v27 (devoluciones)" (158216650950): bif-seo con hasMerchantReturnPolicy = MerchantReturnNotPermitted. Falta que el usuario la publique.
- Envíos: Cali ~1 día; costo variable por domicilio (no nombrar la app) o recoger en la tienda. No se puso shippingDetails porque no hay tarifa fija. Falta saber envío al resto del país.

## 19-dic: tarifas de envío en el checkout
- La tienda usa "envíos por mercado" (el perfil de envíos ya no manda en el checkout; se dejó actualizado igual por si se desactiva).
- Mercado **Colombia** (gid://shopify/Market/41951461574): "Envío nacional por transportadora" $18.000.
- Sub-mercado **Valle del Cauca** (gid://shopify/Market/44120441030): "Domicilio / envío en el Valle del Cauca" $12.000, gratis desde $150.000.
- Sub-mercado **Zonas lejanas** (gid://shopify/Market/44120473798: Amazonas, Arauca, Casanare, Caquetá, Chocó, Guainía, Guaviare, Putumayo, San Andrés, Vaupés, Vichada): $28.000.
- **Recoger en tienda** activado en la Unidad Médica BIF (Cl. 13 #78-54, Ciudad Capri), listo en 24 h, sin costo.
- No mencionar la app que se usa para los domicilios.

## 19-dic: foto de portada
- Portada (v27) usa `bif-portada-familia.jpg`: foto real de Freepik "Cute family walking in a sunset summer park" (familia al atardecer en campo verde, elegida por el usuario), reducida a 2400x1600 porque Shopify no acepta más de 25 MP.
- Licencia gratuita de Freepik: crédito "Imagen de Freepik" en letra muy pequeña en la esquina de la foto (ajuste `credito` de bif-portada, enlace a freepik.es).
- Archivos de prueba (tmp-*) borrados.

## 23-dic
- El usuario publicó la v27 (158216650950): ya es MAIN. Para el próximo cambio de tema hay que duplicarla.

## 23-dic: v28 (auditoría) — sin publicar
- Tema v28 "BIF Bienestar v28 (auditoría)" gid://shopify/OnlineStoreTheme/158353129670 (copia de v27).
- Cambios: pie sin ícono PayPal ("Pagos seguros con Mercado Pago"); logo y encabezado quietos (sin giro, sin encoger, sin barra de progreso); sin botón "volver arriba"; precios sin ",00 COP" (snippets/price.liquid y format-price.liquid con money_without_trailing_zeros, settings currency_code_* = false); botones radio 8; sin campo de cupón en el carrito; "Comprar ahora" como botón secundario; WhatsApp sube sobre la barra fija de compra; textos de confianza y categorías con datos reales; recuadro de compra: "Envío a toda Colombia o recoge gratis en Cali" / "Si llega dañado o vencido, te lo cambiamos".
- Pendiente del usuario: desactivar PayPal (Configuración → Pagos), formato de moneda sin decimales (Configuración → General), publicar v28, activar correo de carrito abandonado.
- Informe con plan priorizado: https://claude.ai/artifact/2xzgLYniQyohTnPEhMDBME
- 23-dic (v28): botón "Instagram" en el pie (aparece cuando se llena "Enlace de Instagram" en el pie de página del editor). Costo de envío bajo el botón de compra (bif-compra `envio_detalle`) y aviso en el carrito "Te faltan $X para el envío gratis en el Valle" (snippets/bif-envio-carrito.liquid, llamado desde snippets/cart-summary.liquid). Total del carrito sin "COP".

## 24-dic: v28 publicada por el usuario (MAIN). v29 sin publicar
- Tema v29 "BIF Bienestar v29 (inicio con buscador)" gid://shopify/OnlineStoreTheme/158412800198 (copia de v28).
- Inicio nuevo: aliados (logos grandes sobre verde) justo debajo del menú → portada (foto familia + qué vendemos) → sección nueva `bif-tienda-inicio` (buscador + categorías al lado que filtran en la página: colecciones y etiquetas sueno, dolor, defensas, estres, energia, digestion, huesos, mujer, piel) → confianza → historia → blog → cta. Secciones `categorias` y `productos` quedan desactivadas.
- Fondos alternados (verde oscuro, verde claro #E6EFDD, crema #F6F1E4) para que no se vea todo blanco. Franja superior con separadores e íconos; botones de íconos con esquinas de 8 px en vez de círculos.
- 24-dic: el usuario publicó la v29 (MAIN). v30 "BIF Bienestar v30 (colores inicio)" 158413095110 sin publicar: laboratorios en blanco sin cuadros, portada en verde oscuro, productos en blanco con buscador debajo del título, "Por qué comprar", historia y blog en verde claro #E6EFDD, más espacio entre secciones. Pendiente (el usuario detuvo la subida): franja "¿Qué quieres cuidar hoy?" sin desplazamiento (CSS guardado fuera del tema, textos cortos en header-group.json).
- 24-dic (v30): página del blog con sección propia `bif-blog-pagina` (mismo diseño que "Consejos para vivir mejor"). Franja "¿Qué quieres cuidar hoy?" subida: cabe completa en computador; en celular 2 filas de 4. Textos cortos: Defensas, Estrés, Energía, Huesos.
- 24-dic: el usuario publicó la v30. v31 "BIF Bienestar v31 (aviso domicilio)" 158413783238 sin publicar: barra superior fija con aviso del domicilio (sin categorías); sin botones de pago rápido (PayPal): blocks/accelerated-checkout.liquid vacío y show_accelerated_checkout_buttons=false; textos de domicilio en Cali desde $8.000 según barrio.
- PENDIENTE DEL USUARIO (no hay API): Entrega local por distancia desde Ciudad Capri: hasta 5 km $7.000, 5–10 km $8.000, más de 10 km $9.000, gratis desde $150.000. (PayPal ya lo desactivó el usuario el 24-dic; comprobado en la tienda.)
- 24-dic: el usuario publicó la v31. v32 "BIF Bienestar v32 (blog unificado)" 158415487174 sin publicar: /blogs/noticias muestra el contenido de la página "blog-de-bienestar" (sección bif-blog-pagina); "Ver el blog" del inicio lleva a /pages/blog-de-bienestar; cierre del inicio (bif-cta) sin árbol.
- 24-dic: el usuario publicó la v32. v33 "BIF Bienestar v33 (logos grandes)" 158428561606 sin publicar: logos de laboratorios más grandes (CSS al final de bif-styles.css).


## 25-dic-2026 – v34 "rediseño profesional" (158458806470, SIN PUBLICAR)
- La v33 (logos grandes, 158428561606) es la publicada. La v34 sale de ella.
- Colores tomados del logo: verde hoja #2F6B2A, verde profundo #1C3A17, fondo verde claro #EFF4EA, dorado #DDA83F para comprar.
- Clases nuevas `b-*` al final de `bif-styles.css`. Se quitaron 837 reglas sin uso. Las 8 secciones viejas salieron del repo; siguen como archivos sin uso dentro de la v34 (Shopify no dejó borrarlas por aquí) y no afectan.
- Aliados sin enlace. Inicio: 12 productos escogidos primero (ajuste "Productos que salen primero"), cada tarjeta dice para qué se usa (`snippets/bif-uso`, sale del primer punto de "¿Para qué se usa?").
- Producto: descripción organizada en `sections/bif-producto-info` + preguntas de envío/pago/cambios + artículos relacionados.
- 8 colecciones nuevas por necesidad, YA EN VIVO (por etiqueta): dormir-mejor, estres-y-animo, defensas-y-gripa, dolor-y-golpes, digestion, energia, huesos-y-articulaciones, ejercicio-y-recuperacion. Enlaces en `snippets/bif-enlace-necesidad`.
- `sections/bif-pagina` dibuja Soluciones, Acerca de y el blog según la página; las demás muestran su texto. `sections/bif-articulo` para los artículos.
- 8 artículos nuevos, YA EN VIVO (41 en total).
- Se quitó de Contacto la pregunta falsa del 15% de descuento.
- Nombres de `{% schema %}`: máximo 25 caracteres, o Shopify rechaza el archivo sin avisar.
- Pendiente del usuario: publicar v34; zonas de Entrega local en Cali ($7.000/$8.000/$9.000); formato de moneda sin decimales.
- Instagram puesto en pie de página, Contacto y datos para Google: https://www.instagram.com/tiendadebienestarbif

## 29-dic-2026 – v35 "productos al entrar" (158644043974, SIN PUBLICAR)
- La v34 es la publicada. La v35 sale de ella.
- Encabezado: logo + "Tienda de Bienestar BIF" (`b-marca`), buscador visible (`b-cabbusca`, abre el buscador de siempre) y menú en segunda línea.
- Portada: banner con frase y foto de la familia, y 5 productos encima (ajuste "Productos sobre la foto"). Aliados va justo después.
- Soluciones, blog y demás páginas: contenido sin cambios.

## 31-dic-2026 – v36 "fotos grandes y tarjetas" (158687854790, PUBLICADA)
- La v35 es la publicada. La v36 sale de ella.
- Celular: fotos de producto más grandes en inicio, categorías, búsqueda y recomendados. `b-recta` (en `bif-tarjeta-pie`) marca las fotos casi cuadradas, que se acercan para quitar el aire blanco.
- Tarjetas blancas en vez de líneas: razones (con ícono elegible), fechas (inicio y Acerca de) y artículos del inicio, de producto y de "Sigue leyendo". La página del blog no cambia.
- El botón "Ver productos" del banner no sale en celular: los productos ya están ahí mismo.

## 31-dic-2026 – v37 "posts al entrar" (158708203718, SIN PUBLICAR)
- La v36 es la publicada. La v37 sale de ella.
- Sección nueva `bif-posts` de primera en el inicio: posts de 1080 x 1350 que pasan solos cada 6 s (ajustable), con puntos y "Pausar". En celular se ve uno; en computador, tres. Cada uno abre su producto; sin producto, abre WhatsApp.
- Se quitaron los 5 productos sobre la foto (la lista quedó vacía en `bif-portada`). La foto de la familia sigue debajo de los posts.
- Time Max sigue en borrador: su post abre WhatsApp.
- El post de Colagoquin está cargado pero OCULTO: dice colágeno, y la ficha y la caja de la tienda dicen plantas para el hígado. Falta que el usuario confirme cuál es el producto real.
- A los posts de Glutaminum y Glutathionum se les borró "Reg. Invima [N.º]", que venía sin número. Originales en `imagenes/posts/` ya corregidos.
