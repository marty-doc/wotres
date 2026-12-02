# web.web_client_api.live_ops_web_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.live_ops_web_events
- **Objects:** 7
- **Updated:** 2026-12-02 11:23:42

## Objects

### web.web_client_api.live_ops_web_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/live_ops_web_events/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LiveOpsWebEventsWebApi", 
    "ShopWebApiMixin", 
    "absolute_import", 
    "w2capi"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.live_ops_web_events.LiveOpsWebEventsWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.shop.ShopWebApiMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.live_ops_web_events.LiveOpsWebEventsWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.live_ops_web_events.LiveOpsWebEventsWebApi"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.web_client_api.live_ops_web_events.ShopWebApiMixin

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.live_ops_web_events.ShopWebApiMixin.openShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.live_ops_web_events.ShopWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.live_ops_web_events.ShopWebApiMixin.openShopExternalBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.live_ops_web_events.ShopWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.live_ops_web_events.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

## Relationships

- web.web_client_api.live_ops_web_events.ShopWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.live_ops_web_events.ShopWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.live_ops_web_events.ShopWebApiMixin.openShopExternalBrowser (Runtime class dictionary)
- web.web_client_api.live_ops_web_events.ShopWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.live_ops_web_events.ShopWebApiMixin.openShop (Runtime class dictionary)
- web.web_client_api.live_ops_web_events.LiveOpsWebEventsWebApi - **INHERITS** -> web.web_client_api.ui.shop.ShopWebApiMixin (Runtime class __bases__)
- web.web_client_api.live_ops_web_events.LiveOpsWebEventsWebApi - **DECLARES_METHOD** -> web.web_client_api.live_ops_web_events.LiveOpsWebEventsWebApi.getHandlers (Runtime class dictionary)