# POS Multiple Barcodes Search

Permite que la busqueda por texto en POS encuentre productos por barcodes adicionales
(definidos en el modulo `product_multiple_barcodes`). No agrega pantallas ni botones.

## Dependencias
- point_of_sale
- product_multiple_barcodes

## Como probar
1) Asignar uno o mas barcodes adicionales a un producto (campo "Additional Barcodes").
2) Abrir una sesion POS.
3) En la barra de busqueda, escribir el barcode adicional.
4) El producto debe aparecer en los resultados.

## Instalacion
1) Copiar el modulo a `/mnt/extra-addons`.
2) Reiniciar el contenedor de Odoo si aplica.
3) Apps -> Update Apps List -> instalar `POS Multiple Barcodes Search`.
4) Recargar la sesion POS (hard refresh) y limpiar cache si es necesario.
