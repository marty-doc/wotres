# web.web_client_api.promo

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.promo
- **Objects:** 24
- **Updated:** 2026-12-02 11:23:42

## Objects

### web.web_client_api.promo

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/promo/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "Field", 
    "IPromoController", 
    "PromoWebApi", 
    "W2CSchema", 
    "_PromoCountSchema", 
    "absolute_import", 
    "dependency", 
    "w2c", 
    "w2capi"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.promo.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.promo.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.promo.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.promo.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.promo.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.promo.IPromoController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "getPromoCount", 
    "getUrlWithAuthParams", 
    "isActive", 
    "isPromoOpen", 
    "isTeaserOpen", 
    "onNewTeaserReceived", 
    "onPromoCountChanged", 
    "onTeaserClosed", 
    "onTeaserShown", 
    "setNewTeaserData", 
    "setUnreadPromoCount", 
    "showFieldPost", 
    "showLastTeaserPromo", 
    "showPromo", 
    "subscribePresenter", 
    "unsubscribePresenter"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.promo.IPromoController.getPromoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.promo.IPromoController.getUrlWithAuthParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Security and Validation

### web.web_client_api.promo.IPromoController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.promo.IPromoController.isPromoOpen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.promo.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.promo.IPromoController.isTeaserOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.promo.IPromoController.setNewTeaserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.promo.IPromoController.setUnreadPromoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.promo.IPromoController.showFieldPost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.promo.IPromoController.showLastTeaserPromo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.promo.IPromoController.showPromo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.promo.IPromoController.subscribePresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presentCb)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.promo.IPromoController.unsubscribePresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presentCb)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.promo.PromoWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_promoCtrl", 
    "getHandlers", 
    "promoCount", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.promo.PromoWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.promo.PromoWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.promo.PromoWebApi.promoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.promo.PromoWebApi"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.promo.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.promo._PromoCountSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "count"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.promo.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.promo.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.web_client_api.promo.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.promo.Field - **DECLARES_METHOD** -> web.web_client_api.promo.Field.hasType (Runtime class dictionary)
- web.web_client_api.promo.Field - **DECLARES_METHOD** -> web.web_client_api.promo.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.promo.IPromoController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.promo.IPromoController - **DECLARES_METHOD** -> web.web_client_api.promo.IPromoController.setUnreadPromoCount (Runtime class dictionary)
- web.web_client_api.promo.IPromoController - **DECLARES_METHOD** -> web.web_client_api.promo.IPromoController.showPromo (Runtime class dictionary)
- web.web_client_api.promo.IPromoController - **DECLARES_METHOD** -> web.web_client_api.promo.IPromoController.setNewTeaserData (Runtime class dictionary)
- web.web_client_api.promo.IPromoController - **DECLARES_PROPERTY** -> web.web_client_api.promo.IPromoController.isPromoOpen (Runtime property descriptor)
- web.web_client_api.promo.IPromoController - **DECLARES_METHOD** -> web.web_client_api.promo.IPromoController.showLastTeaserPromo (Runtime class dictionary)
- web.web_client_api.promo.IPromoController - **DECLARES_METHOD** -> web.web_client_api.promo.IPromoController.subscribePresenter (Runtime class dictionary)
- web.web_client_api.promo.IPromoController - **DECLARES_METHOD** -> web.web_client_api.promo.IPromoController.isTeaserOpen (Runtime class dictionary)
- web.web_client_api.promo.IPromoController - **DECLARES_METHOD** -> web.web_client_api.promo.IPromoController.unsubscribePresenter (Runtime class dictionary)
- web.web_client_api.promo.IPromoController - **DECLARES_METHOD** -> web.web_client_api.promo.IPromoController.getUrlWithAuthParams (Runtime class dictionary)
- web.web_client_api.promo.IPromoController - **DECLARES_METHOD** -> web.web_client_api.promo.IPromoController.isActive (Runtime class dictionary)
- web.web_client_api.promo.IPromoController - **DECLARES_METHOD** -> web.web_client_api.promo.IPromoController.getPromoCount (Runtime class dictionary)
- web.web_client_api.promo.IPromoController - **DECLARES_METHOD** -> web.web_client_api.promo.IPromoController.showFieldPost (Runtime class dictionary)
- web.web_client_api.promo.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.promo - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.promo.PromoWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.promo.PromoWebApi - **DECLARES_METHOD** -> web.web_client_api.promo.PromoWebApi.promoCount (Runtime class dictionary)
- web.web_client_api.promo.PromoWebApi - **DECLARES_METHOD** -> web.web_client_api.promo.PromoWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.promo._PromoCountSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)