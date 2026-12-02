# web.web_client_api.ui.techtree

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.ui.techtree
- **Objects:** 19
- **Updated:** 2026-12-02 11:23:48

## Objects

### web.web_client_api.ui.techtree

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/ui/techtree.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "Field", 
    "IItemsCache", 
    "TechTreeTabWebApiMixin", 
    "W2CSchema", 
    "_OpenTechTreeSchema", 
    "absolute_import", 
    "dependency", 
    "event_dispatcher", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.techtree.Field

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

### web.web_client_api.ui.techtree.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.techtree.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.techtree.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.techtree.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.techtree.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.techtree.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.techtree.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.techtree.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.techtree.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.techtree.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.techtree.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.techtree.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.techtree.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.techtree.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.techtree.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.techtree.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.techtree.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.techtree.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.techtree.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.techtree.TechTreeTabWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "itemsCache", 
    "openResearch", 
    "openTechTree", 
    "openVehicleHubOverview"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.techtree.TechTreeTabWebApiMixin.openResearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.techtree.TechTreeTabWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.ui.techtree.TechTreeTabWebApiMixin.openTechTree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.techtree.TechTreeTabWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.techtree.TechTreeTabWebApiMixin.openVehicleHubOverview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.techtree.TechTreeTabWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### web.web_client_api.ui.techtree.W2CSchema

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

### web.web_client_api.ui.techtree._OpenTechTreeSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "vehicle_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.techtree.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.web_client_api.ui.techtree.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.techtree.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.techtree.Field - **DECLARES_METHOD** -> web.web_client_api.ui.techtree.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.techtree.Field - **DECLARES_METHOD** -> web.web_client_api.ui.techtree.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.techtree._OpenTechTreeSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.techtree.TechTreeTabWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.techtree.TechTreeTabWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.techtree.TechTreeTabWebApiMixin.openResearch (Runtime class dictionary)
- web.web_client_api.ui.techtree.TechTreeTabWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.techtree.TechTreeTabWebApiMixin.openVehicleHubOverview (Runtime class dictionary)
- web.web_client_api.ui.techtree.TechTreeTabWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.techtree.TechTreeTabWebApiMixin.openTechTree (Runtime class dictionary)
- web.web_client_api.ui.techtree - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.ui.techtree.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.ui.techtree.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.ui.techtree.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.ui.techtree.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.ui.techtree.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.ui.techtree.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.ui.techtree.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.ui.techtree.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.ui.techtree.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.ui.techtree.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.ui.techtree.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.ui.techtree.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.ui.techtree.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.ui.techtree.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.ui.techtree.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.ui.techtree - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)