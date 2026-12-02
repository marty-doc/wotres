# gui.platform.product_purchase

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Store and Purchases
- **Identifier:** REPL://module/gui.platform.product_purchase
- **Objects:** 7
- **Updated:** 2026-12-02 11:14:55

## Objects

### gui.platform.product_purchase

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/product_purchase/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "IWotShopPurchaseController", 
    "WotShopPurchaseController", 
    "getProductPurchaseControllers", 
    "typing", 
    "wot_shop_purchase_controller"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.product_purchase.IWotShopPurchaseController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "purchaseProduct"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.product_purchase.IWotShopPurchaseController.purchaseProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storefront, productCode, productPrice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.IWotShopPurchaseController"
}

### gui.platform.product_purchase.WotShopPurchaseController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_WotShopPurchaseController__purchaseProduct", 
    "_WotShopPurchaseController__webCtrl", 
    "purchaseProduct"
  ], 
  "bases": [
    "skeletons.gui.platform.product_purchase_controller.IWotShopPurchaseController"
  ]
}

### gui.platform.product_purchase.WotShopPurchaseController._WotShopPurchaseController__purchaseProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.WotShopPurchaseController"
}

### gui.platform.product_purchase.WotShopPurchaseController.purchaseProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.WotShopPurchaseController"
}

### gui.platform.product_purchase.getProductPurchaseControllers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- gui.platform.product_purchase.WotShopPurchaseController - **INHERITS** -> skeletons.gui.platform.product_purchase_controller.IWotShopPurchaseController (Runtime class __bases__)
- gui.platform.product_purchase.WotShopPurchaseController - **DECLARES_METHOD** -> gui.platform.product_purchase.WotShopPurchaseController.purchaseProduct (Runtime class dictionary)
- gui.platform.product_purchase.WotShopPurchaseController - **DECLARES_METHOD** -> gui.platform.product_purchase.WotShopPurchaseController._WotShopPurchaseController__purchaseProduct (Runtime class dictionary)
- gui.platform.product_purchase.IWotShopPurchaseController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.product_purchase.IWotShopPurchaseController - **DECLARES_METHOD** -> gui.platform.product_purchase.IWotShopPurchaseController.purchaseProduct (Runtime class dictionary)
- gui.platform.product_purchase - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.platform.product_purchase - **IMPORTS** -> gui.platform.product_purchase.wot_shop_purchase_controller (Runtime module namespace reference)