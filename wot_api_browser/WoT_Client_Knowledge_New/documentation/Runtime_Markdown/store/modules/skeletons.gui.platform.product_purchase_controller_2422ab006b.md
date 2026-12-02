# skeletons.gui.platform.product_purchase_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Store and Purchases
- **Identifier:** REPL://module/skeletons.gui.platform.product_purchase_controller
- **Objects:** 10
- **Updated:** 2026-12-02 11:22:47

## Objects

### skeletons.gui.platform.product_purchase_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/platform/product_purchase_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IWotShopPurchaseController", 
    "WotShopPrice", 
    "absolute_import", 
    "namedtuple"
  ]
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.product_purchase_controller.IWotShopPurchaseController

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

### skeletons.gui.platform.product_purchase_controller.IWotShopPurchaseController.purchaseProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storefront, productCode, productPrice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.product_purchase_controller.IWotShopPurchaseController"
}

### skeletons.gui.platform.product_purchase_controller.WotShopPrice

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

WotShopPrice(currency, value)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "currency", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### skeletons.gui.platform.product_purchase_controller.WotShopPrice._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.product_purchase_controller.WotShopPrice"
}

### skeletons.gui.platform.product_purchase_controller.WotShopPrice._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new WotShopPrice object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.product_purchase_controller.WotShopPrice"
}

### skeletons.gui.platform.product_purchase_controller.WotShopPrice._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new WotShopPrice object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.product_purchase_controller.WotShopPrice"
}

### skeletons.gui.platform.product_purchase_controller.WotShopPrice.currency

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.platform.product_purchase_controller.WotShopPrice"
}

### skeletons.gui.platform.product_purchase_controller.WotShopPrice.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.platform.product_purchase_controller.WotShopPrice"
}

### skeletons.gui.platform.product_purchase_controller.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- skeletons.gui.platform.product_purchase_controller.IWotShopPurchaseController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.platform.product_purchase_controller.IWotShopPurchaseController - **DECLARES_METHOD** -> skeletons.gui.platform.product_purchase_controller.IWotShopPurchaseController.purchaseProduct (Runtime class dictionary)
- skeletons.gui.platform.product_purchase_controller.WotShopPrice - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- skeletons.gui.platform.product_purchase_controller.WotShopPrice - **DECLARES_METHOD** -> skeletons.gui.platform.product_purchase_controller.WotShopPrice._replace (Runtime class dictionary)
- skeletons.gui.platform.product_purchase_controller.WotShopPrice - **DECLARES_METHOD** -> skeletons.gui.platform.product_purchase_controller.WotShopPrice._make (Runtime class dictionary)
- skeletons.gui.platform.product_purchase_controller.WotShopPrice - **DECLARES_PROPERTY** -> skeletons.gui.platform.product_purchase_controller.WotShopPrice.value (Runtime property descriptor)
- skeletons.gui.platform.product_purchase_controller.WotShopPrice - **DECLARES_PROPERTY** -> skeletons.gui.platform.product_purchase_controller.WotShopPrice.currency (Runtime property descriptor)
- skeletons.gui.platform.product_purchase_controller.WotShopPrice - **DECLARES_METHOD** -> skeletons.gui.platform.product_purchase_controller.WotShopPrice._asdict (Runtime class dictionary)