/** @odoo-module */

import { PosDB } from "@point_of_sale/app/store/db";
import { patch } from "@web/core/utils/patch";

patch(PosDB.prototype, {
    _product_search_string(product) {
        const base = super._product_search_string(...arguments);
        const extraBarcodes = product.pos_multi_barcodes || [];
        if (!extraBarcodes.length) {
            return base;
        }
        return base.replace("\n", `|${extraBarcodes.join("|")}\n`);
    },
});
