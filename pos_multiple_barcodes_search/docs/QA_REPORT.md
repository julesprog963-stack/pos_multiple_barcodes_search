# QA Report - POS Multiple Barcodes Search

Fecha: 2025-01-13

## 1) Resumen de funcionalidad verificada
- El modulo agrega barcodes adicionales al payload de productos cargados al POS.
- El POS incluye esos barcodes en el string de busqueda para que el match por texto sea nativo.
- No se modifican pantallas ni flujos de escaneo.

## 2) Checklist de estabilidad (backend, frontend, assets)
- Backend loader: herencia valida en `pos.session._get_pos_ui_product_product`.
- Payload: se agrega `pos_multi_barcodes` como lista plana de strings.
- Frontend patch: `patch()` oficial sobre `PosDB.prototype._product_search_string`.
- Assets: bundle usado `point_of_sale._assets_pos`.
- Fallback seguro: si no hay barcodes adicionales, no cambia el comportamiento.

## 3) Evidencia de validacion contra core (Odoo 17)
- Asset bundle POS: `./odoo_core/addons/point_of_sale/__manifest__.py` contiene `point_of_sale._assets_pos`.
- Search string: `./odoo_core/addons/point_of_sale/static/src/app/store/db.js` metodo `_product_search_string`.
- Patch JS oficial: import `patch` desde `@web/core/utils/patch` (patron usado en varios addons).
- Loader POS productos: `./odoo_core/addons/point_of_sale/models/pos_session.py` metodo `_get_pos_ui_product_product`.

## 4) Evidencia de pruebas (pasos reproducibles)
No se ejecutaron pruebas UI en este entorno. Pasos sugeridos:
1) Crear/seleccionar productos:
   - P1: barcode principal = 111, adicionales = A111, A112
   - P2: barcode principal = vacio, adicionales = B200
   - P3: barcode principal = 333, adicionales = vacio
2) Abrir POS y hacer hard refresh.
3) Buscar en barra POS:
   - A111 => P1
   - A112 => P1
   - B200 => P2
   - 333  => P3
   - 111  => P1
4) Verificar que busquedas por nombre y default_code siguen funcionando.

## 5) Riesgos conocidos y mitigacion
- Icono no es 512x512: el archivo actual es 1024x1024.
  - Mitigacion: redimensionar a 512x512 antes de publicar en Apps.
- Carga de payload adicional: si hay muchos barcodes adicionales, el payload puede crecer.
  - Mitigacion: el loader solo agrega listas planas y hace un unico `search_read` por carga.

## 6) Performance (observaciones)
- El modulo agrega un `search_read` por carga de productos, no por tecla.
- No se agregan RPC en busquedas en vivo.

## 7) Resultado QA
PASS with notes
- Nota: ajustar el icono a 512x512 para cumplir el requisito de Apps.
