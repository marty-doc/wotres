# gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item
- **Objects:** 17
- **Updated:** 2026-12-02 11:12:41

## Objects

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/mode_selector/items/strongholds_mode_selector_item.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ModeSelectorLegacyItem", 
    "R", 
    "StrongholdsModeSelectorItem", 
    "backport", 
    "g_clanCache", 
    "g_clientUpdateManager"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem._getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem.getFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem.isSelectable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem.modeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Clans and Team Play, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_StrongholdsModeSelectorItem__clanInfoUpdateHandler", 
    "_StrongholdsModeSelectorItem__resolveClanText", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onDisposing", 
    "_onInitializing"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem._StrongholdsModeSelectorItem__clanInfoUpdateHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem._StrongholdsModeSelectorItem__resolveClanText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem._onDisposing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.g_clanCache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem._StrongholdsModeSelectorItem__clanInfoUpdateHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem._StrongholdsModeSelectorItem__resolveClanText (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)