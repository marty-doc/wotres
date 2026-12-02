# web.web_client_api.ui.premium

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.ui.premium
- **Objects:** 6
- **Updated:** 2026-12-02 11:23:47

## Objects

### web.web_client_api.ui.premium

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/ui/premium.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "PremiumViewsWebApiMixin", 
    "W2CSchema", 
    "absolute_import", 
    "shared_events", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.premium.PremiumViewsWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "openMapsBlacklistView", 
    "openPremiumDashboardWindow"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### web.web_client_api.ui.premium.PremiumViewsWebApiMixin.openMapsBlacklistView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.premium.PremiumViewsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### web.web_client_api.ui.premium.PremiumViewsWebApiMixin.openPremiumDashboardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.premium.PremiumViewsWebApiMixin"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.premium.W2CSchema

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

### web.web_client_api.ui.premium.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

## Relationships

- web.web_client_api.ui.premium.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.premium.PremiumViewsWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.premium.PremiumViewsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.premium.PremiumViewsWebApiMixin.openMapsBlacklistView (Runtime class dictionary)
- web.web_client_api.ui.premium.PremiumViewsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.premium.PremiumViewsWebApiMixin.openPremiumDashboardWindow (Runtime class dictionary)
- web.web_client_api.ui.premium - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)