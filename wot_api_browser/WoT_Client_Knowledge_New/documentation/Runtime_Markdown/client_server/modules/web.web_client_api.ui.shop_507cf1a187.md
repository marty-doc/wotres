# web.web_client_api.ui.shop

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.ui.shop
- **Objects:** 12
- **Updated:** 2026-12-02 11:23:48

## Objects

### web.web_client_api.ui.shop

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/ui/shop.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "Field", 
    "ShopWebApiMixin", 
    "W2CSchema", 
    "_OpenShopSchema", 
    "absolute_import", 
    "basestring", 
    "event_dispatcher", 
    "events", 
    "g_eventBus", 
    "hideWebBrowserOverlay", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.shop.Field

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

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.shop.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.shop.Field"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.shop.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.shop.Field"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.shop.ShopWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "openShop", 
    "openShopExternalBrowser"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.shop.ShopWebApiMixin.openShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.shop.ShopWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.shop.ShopWebApiMixin.openShopExternalBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.shop.ShopWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.shop.W2CSchema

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

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.shop._OpenShopSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "path"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.shop.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### web.web_client_api.ui.shop.hideWebBrowserOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.shop.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

## Relationships

- web.web_client_api.ui.shop.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.shop.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.shop.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.shop.Field - **DECLARES_METHOD** -> web.web_client_api.ui.shop.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.shop.Field - **DECLARES_METHOD** -> web.web_client_api.ui.shop.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.shop.ShopWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.shop.ShopWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.shop.ShopWebApiMixin.openShopExternalBrowser (Runtime class dictionary)
- web.web_client_api.ui.shop.ShopWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.shop.ShopWebApiMixin.openShop (Runtime class dictionary)
- web.web_client_api.ui.shop - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- web.web_client_api.ui.shop - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- web.web_client_api.ui.shop._OpenShopSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)