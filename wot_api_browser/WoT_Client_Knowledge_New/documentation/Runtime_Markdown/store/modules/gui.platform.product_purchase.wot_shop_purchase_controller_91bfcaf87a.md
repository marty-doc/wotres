# gui.platform.product_purchase.wot_shop_purchase_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Store and Purchases
- **Identifier:** REPL://module/gui.platform.product_purchase.wot_shop_purchase_controller
- **Objects:** 53
- **Updated:** 2026-12-02 11:14:55

## Objects

### gui.platform.product_purchase.wot_shop_purchase_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/product_purchase/wot_shop_purchase_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "AsyncReturn", 
    "IWebController", 
    "IWotShopPurchaseController", 
    "WotShopPrice", 
    "WotShopPurchaseController", 
    "WotShopPurchaseStorefrontProductCtx", 
    "_logger", 
    "adisp_process", 
    "await_callback", 
    "dependency", 
    "logging", 
    "partial", 
    "wg_async"
  ]
}

### gui.platform.product_purchase.wot_shop_purchase_controller.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWebController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.IWotShopPurchaseController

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

### gui.platform.product_purchase.wot_shop_purchase_controller.IWotShopPurchaseController.purchaseProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storefront, productCode, productPrice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.IWotShopPurchaseController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice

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

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new WotShopPrice object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new WotShopPrice object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice.currency

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseController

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

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseController._WotShopPurchaseController__purchaseProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseController.purchaseProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseController"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_WotShopPurchaseStorefrontProductCtx__expectedPrice", 
    "_WotShopPurchaseStorefrontProductCtx__productCode", 
    "_WotShopPurchaseStorefrontProductCtx__storefront", 
    "getExpectedPrice", 
    "getProductCode", 
    "getRequestType", 
    "getStorefront", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.getExpectedPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.getProductCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.getStorefront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx"
}

### gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx"
}

### gui.platform.product_purchase.wot_shop_purchase_controller._logger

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

### gui.platform.product_purchase.wot_shop_purchase_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### gui.platform.product_purchase.wot_shop_purchase_controller.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.platform.product_purchase.wot_shop_purchase_controller.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.product_purchase.wot_shop_purchase_controller.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.platform.product_purchase.wot_shop_purchase_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.platform.product_purchase.wot_shop_purchase_controller.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.invalidate (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.addListener (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.requestUsers (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.stop (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.fini (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.sendRequest (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.login (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.removeListener (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getLimits (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.isAvailable (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_PROPERTY** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.isStarted (Runtime property descriptor)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.start (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.init (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.changeState (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getStateID (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.isEnabled (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWebController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice._replace (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice._make (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice - **DECLARES_PROPERTY** -> gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice.value (Runtime property descriptor)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice - **DECLARES_PROPERTY** -> gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice.currency (Runtime property descriptor)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPrice._asdict (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.isClanSyncRequired (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.isCaching (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.getProductCode (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.getRequestType (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.getExpectedPrice (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseStorefrontProductCtx.getStorefront (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.platform.product_purchase.wot_shop_purchase_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWotShopPurchaseController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.product_purchase.wot_shop_purchase_controller.IWotShopPurchaseController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.IWotShopPurchaseController.purchaseProduct (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseController - **INHERITS** -> skeletons.gui.platform.product_purchase_controller.IWotShopPurchaseController (Runtime class __bases__)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseController.purchaseProduct (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseController - **DECLARES_METHOD** -> gui.platform.product_purchase.wot_shop_purchase_controller.WotShopPurchaseController._WotShopPurchaseController__purchaseProduct (Runtime class dictionary)
- gui.platform.product_purchase.wot_shop_purchase_controller.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)