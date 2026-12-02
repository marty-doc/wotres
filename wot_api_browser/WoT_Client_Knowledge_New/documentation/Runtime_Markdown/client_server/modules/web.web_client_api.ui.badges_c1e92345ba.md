# web.web_client_api.ui.badges

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.ui.badges
- **Objects:** 5
- **Updated:** 2026-12-02 11:23:46

## Objects

### web.web_client_api.ui.badges

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/ui/badges.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BadgesWebApiMixin", 
    "W2CSchema", 
    "absolute_import", 
    "shared_events", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.badges.BadgesWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "openBadges"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.badges.BadgesWebApiMixin.openBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.badges.BadgesWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.badges.W2CSchema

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

### web.web_client_api.ui.badges.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.web_client_api.ui.badges.BadgesWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.badges.BadgesWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.badges.BadgesWebApiMixin.openBadges (Runtime class dictionary)
- web.web_client_api.ui.badges.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.badges - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)