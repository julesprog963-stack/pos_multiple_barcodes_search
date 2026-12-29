{
    "name": "POS Multiple Barcodes Search",
    "version": "17.0.1.0.0",
    "category": "Point of Sale",
    "summary": "Allow POS search to match additional product barcodes",
    "author": "JDA SOLUTIONS",
    "license": "LGPL-3",
    "depends": ["point_of_sale", "product_multiple_barcodes"],
    "assets": {
        "point_of_sale._assets_pos": [
            "pos_multiple_barcodes_search/static/src/app/pos_multi_barcodes_search.js",
        ],
    },
    "installable": True,
    "application": False,
    "images": ["static/description/banner.png"],
}
