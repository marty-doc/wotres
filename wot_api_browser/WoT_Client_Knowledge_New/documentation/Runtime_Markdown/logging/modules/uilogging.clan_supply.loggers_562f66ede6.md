# uilogging.clan_supply.loggers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/uilogging.clan_supply.loggers
- **Objects:** 13
- **Updated:** 2026-12-02 11:23:12

## Objects

### uilogging.clan_supply.loggers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/clan_supply/loggers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ClanSupplyEventLogger", 
    "ClanSupplyLogAction", 
    "FEATURE", 
    "MetricsLogger", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "g_clanCache", 
    "json"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### uilogging.clan_supply.loggers.ClanSupplyEventLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_eventParent", 
    "logCloseEvent", 
    "logOpenEvent"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### uilogging.clan_supply.loggers.ClanSupplyEventLogger.logCloseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.clan_supply.loggers.ClanSupplyEventLogger"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### uilogging.clan_supply.loggers.ClanSupplyEventLogger.logOpenEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, parentScreen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.clan_supply.loggers.ClanSupplyEventLogger"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### uilogging.clan_supply.loggers.ClanSupplyLogAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CLOSE", 
    "OPEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### uilogging.clan_supply.loggers.ClanSupplyLogAction._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.clan_supply.loggers.ClanSupplyLogAction"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### uilogging.clan_supply.loggers.FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

clan_supply

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### uilogging.clan_supply.loggers.MetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables

### uilogging.clan_supply.loggers.MetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.clan_supply.loggers.MetricsLogger"
}

### uilogging.clan_supply.loggers.MetricsLogger.logOnce

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.clan_supply.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables

### uilogging.clan_supply.loggers.MetricsLogger.stopAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.clan_supply.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables

### uilogging.clan_supply.loggers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### uilogging.clan_supply.loggers.g_clanCache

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

**Additional Topics:** Clans and Team Play, Equipment and Consumables

## Relationships

- uilogging.clan_supply.loggers.ClanSupplyLogAction - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.clan_supply.loggers.ClanSupplyLogAction - **DECLARES_METHOD** -> uilogging.clan_supply.loggers.ClanSupplyLogAction._member_type_ (Runtime class dictionary)
- uilogging.clan_supply.loggers.MetricsLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.clan_supply.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.clan_supply.loggers.MetricsLogger.log (Runtime class dictionary)
- uilogging.clan_supply.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.clan_supply.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.clan_supply.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.clan_supply.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.clan_supply.loggers - **IMPORTS** -> json (Runtime module namespace reference)
- uilogging.clan_supply.loggers - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- uilogging.clan_supply.loggers.ClanSupplyEventLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.clan_supply.loggers.ClanSupplyEventLogger - **DECLARES_METHOD** -> uilogging.clan_supply.loggers.ClanSupplyEventLogger.logCloseEvent (Runtime class dictionary)
- uilogging.clan_supply.loggers.ClanSupplyEventLogger - **DECLARES_METHOD** -> uilogging.clan_supply.loggers.ClanSupplyEventLogger.logOpenEvent (Runtime class dictionary)