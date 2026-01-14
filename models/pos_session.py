from odoo import models


class PosSession(models.Model):
    _inherit = "pos.session"

    def _get_pos_ui_product_product(self, params):
        products = super()._get_pos_ui_product_product(params)
        product_ids = [product["id"] for product in products]
        if not product_ids:
            return products
        barcode_rows = self.env["product.barcode.multi"].search_read(
            [("product_id", "in", product_ids)], ["name", "product_id"]
        )
        barcodes_by_product = {}
        for row in barcode_rows:
            product_id = row["product_id"][0]
            barcodes_by_product.setdefault(product_id, []).append(row["name"])
        for product in products:
            product["pos_multi_barcodes"] = barcodes_by_product.get(product["id"], [])
        return products
