# gui.platform.products_fetcher.wot_shop.controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Store and Purchases
- **Identifier:** REPL://module/gui.platform.products_fetcher.wot_shop.controller
- **Objects:** 53
- **Updated:** 2026-12-02 11:14:59

## Objects

### gui.platform.products_fetcher.wot_shop.controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/products_fetcher/wot_shop/controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AccountLimitsDescriptor", 
    "CategoriesDescriptor", 
    "IWotShopFetchController", 
    "ProductDescriptor", 
    "ProductsFetchController", 
    "WotShopFetchResult", 
    "WotShopFetcherController", 
    "WotShopGetStorefrontProductsCtx", 
    "_logger", 
    "logging"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "limitedQuantity", 
    "personalCount", 
    "personalLimit", 
    "purchaseAllowed"
  ], 
  "bases": [
    "gui.platform.products_fetcher.product_descriptor.ProductDescriptor"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor.limitedQuantity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor.personalCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor.personalLimit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor.purchaseAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor"
}

### gui.platform.products_fetcher.wot_shop.controller.CategoriesDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "code", 
    "metadata"
  ], 
  "bases": [
    "gui.platform.products_fetcher.product_descriptor.ProductDescriptor"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.CategoriesDescriptor.code

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.CategoriesDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.CategoriesDescriptor.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.CategoriesDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.IWotShopFetchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getProducts"
  ], 
  "bases": [
    "skeletons.gui.platform.product_fetch_controller.IProductFetchController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.IWotShopFetchController.getProducts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.IWotShopFetchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "categories", 
    "category", 
    "currencyName", 
    "description", 
    "discountPrice", 
    "entitlements", 
    "originalPrice", 
    "price", 
    "productCode", 
    "productID", 
    "promotion", 
    "purchasable"
  ], 
  "bases": [
    "gui.platform.products_fetcher.product_descriptor.ProductDescriptor"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.categories

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.category

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.currencyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.discountPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.entitlements

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.originalPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.productCode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.productID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.promotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.purchasable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_createDescriptors", 
    "_requestProducts", 
    "_webCtrl", 
    "dataGetKey", 
    "defaultProductDescriptor", 
    "downloadRequired", 
    "getProducts", 
    "platformFetchCtx", 
    "platformParams", 
    "productIDToDescriptor", 
    "reset"
  ], 
  "bases": [
    "gui.platform.products_fetcher.controller.FetchController", 
    "skeletons.gui.platform.product_fetch_controller.IProductFetchController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController._createDescriptors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, productsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController._requestProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController.defaultProductDescriptor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController.getProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController.platformFetchCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController.platformParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getAccountLimits", 
    "getCategories", 
    "getData", 
    "setAccountLimits", 
    "setCategories", 
    "stop"
  ], 
  "bases": [
    "gui.platform.products_fetcher.fetch_result.FetchResult"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.getAccountLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.getCategories

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.setAccountLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.setCategories

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, categories)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_createDescriptors", 
    "_fetchResultType", 
    "accountLimitsDescriptor", 
    "categoriesDescriptor", 
    "dataGetKey", 
    "downloadRequired", 
    "getProducts", 
    "platformFetchCtx", 
    "productDescriptor"
  ], 
  "bases": [
    "gui.platform.products_fetcher.controller.ProductsFetchController", 
    "skeletons.gui.platform.product_fetch_controller.IWotShopFetchController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController._createDescriptors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController._fetchResultType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController.accountLimitsDescriptor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController.categoriesDescriptor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController.getProducts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController.platformFetchCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController.productDescriptor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_WotShopGetStorefrontProductsCtx__storefront", 
    "getRequestType", 
    "getStorefront", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx"
}

### gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx.getStorefront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx"
}

### gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx"
}

### gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx"
}

### gui.platform.products_fetcher.wot_shop.controller._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController - **INHERITS** -> gui.platform.products_fetcher.controller.FetchController (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController - **INHERITS** -> skeletons.gui.platform.product_fetch_controller.IProductFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController.reset (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController._createDescriptors (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController._requestProducts (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController.defaultProductDescriptor (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController.platformParams (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController.platformFetchCtx (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.ProductsFetchController.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.platform.products_fetcher.wot_shop.controller.IWotShopFetchController - **INHERITS** -> skeletons.gui.platform.product_fetch_controller.IProductFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.controller.IWotShopFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.IWotShopFetchController.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor - **INHERITS** -> gui.platform.products_fetcher.product_descriptor.ProductDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.category (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.productCode (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.discountPrice (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.description (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.purchasable (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.price (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.originalPrice (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.entitlements (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.promotion (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.currencyName (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.categories (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.wot_shop.controller.ProductDescriptor.productID (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.platform.products_fetcher.wot_shop.controller.CategoriesDescriptor - **INHERITS** -> gui.platform.products_fetcher.product_descriptor.ProductDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.controller.CategoriesDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.wot_shop.controller.CategoriesDescriptor.code (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.CategoriesDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.wot_shop.controller.CategoriesDescriptor.metadata (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult - **INHERITS** -> gui.platform.products_fetcher.fetch_result.FetchResult (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.stop (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.getAccountLimits (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.getCategories (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.setAccountLimits (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.setCategories (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.WotShopFetchResult.getData (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor - **INHERITS** -> gui.platform.products_fetcher.product_descriptor.ProductDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor.purchaseAllowed (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor.limitedQuantity (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor.personalCount (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.wot_shop.controller.AccountLimitsDescriptor.personalLimit (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx.getRequestType (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx.isClanSyncRequired (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx.isCaching (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.WotShopGetStorefrontProductsCtx.getStorefront (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController - **INHERITS** -> gui.platform.products_fetcher.controller.ProductsFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController - **INHERITS** -> skeletons.gui.platform.product_fetch_controller.IWotShopFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController._createDescriptors (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController.categoriesDescriptor (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController.productDescriptor (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController._fetchResultType (Runtime property descriptor)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController.accountLimitsDescriptor (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController.platformFetchCtx (Runtime class dictionary)
- gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController - **DECLARES_METHOD** -> gui.platform.products_fetcher.wot_shop.controller.WotShopFetcherController.getProducts (Runtime class dictionary)