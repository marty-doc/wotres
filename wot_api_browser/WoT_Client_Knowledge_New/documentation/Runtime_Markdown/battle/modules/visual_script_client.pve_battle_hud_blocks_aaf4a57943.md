# visual_script_client.pve_battle_hud_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/visual_script_client.pve_battle_hud_blocks
- **Objects:** 37
- **Updated:** 2026-12-02 11:23:37

## Objects

### visual_script_client.pve_battle_hud_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/pve_battle_hud_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "ClientBattleHUDWidgetSettings", 
    "PropertySlotSpec", 
    "SLOT_TYPE", 
    "SetAllyListSettings", 
    "SetBattleCommunicationsSettings", 
    "SetChatSettings", 
    "SetEnemyListSettings", 
    "SetMinimapSettings", 
    "SetPrebattleCountdownSettings", 
    "SetPrimaryObjectiveSettings", 
    "SetProgressCounterSettings", 
    "SetRespawnHUDSetting", 
    "SetSecondaryObjectiveSettings", 
    "SettingType", 
    "WidgetType", 
    "_logger", 
    "absolute_import", 
    "arrayOf", 
    "dependencyImporter", 
    "getPveHudLogger", 
    "settings"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ClientBattleHUDWidgetSettings__getSettingValue", 
    "_ClientBattleHUDWidgetSettings__makeSettingsSlot", 
    "_ID_SLOT", 
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE", 
    "_execute", 
    "blockAspects", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings._ClientBattleHUDWidgetSettings__getSettingValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slot, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings._ClientBattleHUDWidgetSettings__makeSettingsSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotSpec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### visual_script_client.pve_battle_hud_blocks.PropertySlotSpec

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "defaultValue", 
    "editorData", 
    "required", 
    "slotName", 
    "slotType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.pve_battle_hud_blocks.SLOT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.pve_battle_hud_blocks.SetAllyListSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE"
  ], 
  "bases": [
    "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.pve_battle_hud_blocks.SetAllyListSettings._SETTINGS_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.SetAllyListSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### visual_script_client.pve_battle_hud_blocks.SetBattleCommunicationsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE"
  ], 
  "bases": [
    "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### visual_script_client.pve_battle_hud_blocks.SetBattleCommunicationsSettings._SETTINGS_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.SetBattleCommunicationsSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### visual_script_client.pve_battle_hud_blocks.SetChatSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE"
  ], 
  "bases": [
    "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### visual_script_client.pve_battle_hud_blocks.SetChatSettings._SETTINGS_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.SetChatSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### visual_script_client.pve_battle_hud_blocks.SetEnemyListSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE"
  ], 
  "bases": [
    "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.pve_battle_hud_blocks.SetEnemyListSettings._SETTINGS_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.SetEnemyListSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### visual_script_client.pve_battle_hud_blocks.SetMinimapSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE"
  ], 
  "bases": [
    "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Battle Interface and HUD, Resources and Configuration

### visual_script_client.pve_battle_hud_blocks.SetMinimapSettings._SETTINGS_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.SetMinimapSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Battle Interface and HUD

### visual_script_client.pve_battle_hud_blocks.SetPrebattleCountdownSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE"
  ], 
  "bases": [
    "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.pve_battle_hud_blocks.SetPrebattleCountdownSettings._SETTINGS_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.SetPrebattleCountdownSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### visual_script_client.pve_battle_hud_blocks.SetPrimaryObjectiveSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ICONS", 
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE"
  ], 
  "bases": [
    "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### visual_script_client.pve_battle_hud_blocks.SetPrimaryObjectiveSettings._SETTINGS_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.SetPrimaryObjectiveSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### visual_script_client.pve_battle_hud_blocks.SetProgressCounterSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE"
  ], 
  "bases": [
    "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
  ]
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### visual_script_client.pve_battle_hud_blocks.SetProgressCounterSettings._SETTINGS_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.SetProgressCounterSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### visual_script_client.pve_battle_hud_blocks.SetRespawnHUDSetting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE"
  ], 
  "bases": [
    "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.pve_battle_hud_blocks.SetRespawnHUDSetting._SETTINGS_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.SetRespawnHUDSetting"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### visual_script_client.pve_battle_hud_blocks.SetSecondaryObjectiveSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ICONS", 
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE"
  ], 
  "bases": [
    "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### visual_script_client.pve_battle_hud_blocks.SetSecondaryObjectiveSettings._SETTINGS_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.SetSecondaryObjectiveSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### visual_script_client.pve_battle_hud_blocks.SettingType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "GENERAL", 
    "ITEM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.pve_battle_hud_blocks.SettingType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.SettingType"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text

### visual_script_client.pve_battle_hud_blocks.WidgetType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ALLY_LIST", 
    "BATTLE_COMMUNICATION", 
    "CHAT", 
    "COUNTDOWN", 
    "ENEMY_LIST", 
    "MINIMAP", 
    "PRIMARY_OBJECTIVE", 
    "PROGRESS_COUNTER", 
    "RESPAWN_HUD", 
    "SECONDARY_OBJECTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### visual_script_client.pve_battle_hud_blocks.WidgetType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.WidgetType"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### visual_script_client.pve_battle_hud_blocks._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### visual_script_client.pve_battle_hud_blocks.arrayOf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.pve_battle_hud_blocks.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.pve_battle_hud_blocks.getPveHudLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

## Relationships

- visual_script_client.pve_battle_hud_blocks.SetMinimapSettings - **INHERITS** -> visual_script_client.pve_common.ClientBattleHUDWidgetSettings (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetMinimapSettings - **DECLARES_METHOD** -> visual_script_client.pve_battle_hud_blocks.SetMinimapSettings._SETTINGS_MODEL (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks.SettingType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SettingType - **DECLARES_METHOD** -> visual_script_client.pve_battle_hud_blocks.SettingType._member_type_ (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks.SetRespawnHUDSetting - **INHERITS** -> visual_script_client.pve_common.ClientBattleHUDWidgetSettings (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetRespawnHUDSetting - **DECLARES_METHOD** -> visual_script_client.pve_battle_hud_blocks.SetRespawnHUDSetting._SETTINGS_MODEL (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings - **INHERITS** -> visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings - **DECLARES_METHOD** -> visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings._ClientBattleHUDWidgetSettings__makeSettingsSlot (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings - **DECLARES_METHOD** -> visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings._execute (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings - **DECLARES_METHOD** -> visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings._ClientBattleHUDWidgetSettings__getSettingValue (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings - **DECLARES_METHOD** -> visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings.blockAspects (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings - **DECLARES_METHOD** -> visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings.validate (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks.PropertySlotSpec - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetAllyListSettings - **INHERITS** -> visual_script_client.pve_common.ClientBattleHUDWidgetSettings (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetAllyListSettings - **DECLARES_METHOD** -> visual_script_client.pve_battle_hud_blocks.SetAllyListSettings._SETTINGS_MODEL (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks.SetBattleCommunicationsSettings - **INHERITS** -> visual_script_client.pve_common.ClientBattleHUDWidgetSettings (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetBattleCommunicationsSettings - **DECLARES_METHOD** -> visual_script_client.pve_battle_hud_blocks.SetBattleCommunicationsSettings._SETTINGS_MODEL (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks.SetPrebattleCountdownSettings - **INHERITS** -> visual_script_client.pve_common.ClientBattleHUDWidgetSettings (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetPrebattleCountdownSettings - **DECLARES_METHOD** -> visual_script_client.pve_battle_hud_blocks.SetPrebattleCountdownSettings._SETTINGS_MODEL (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks.WidgetType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.WidgetType - **DECLARES_METHOD** -> visual_script_client.pve_battle_hud_blocks.WidgetType._member_type_ (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks - **IMPORTS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings (Runtime module namespace reference)
- visual_script_client.pve_battle_hud_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetChatSettings - **INHERITS** -> visual_script_client.pve_common.ClientBattleHUDWidgetSettings (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetChatSettings - **DECLARES_METHOD** -> visual_script_client.pve_battle_hud_blocks.SetChatSettings._SETTINGS_MODEL (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- visual_script_client.pve_battle_hud_blocks.SetProgressCounterSettings - **INHERITS** -> visual_script_client.pve_common.ClientBattleHUDWidgetSettings (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetProgressCounterSettings - **DECLARES_METHOD** -> visual_script_client.pve_battle_hud_blocks.SetProgressCounterSettings._SETTINGS_MODEL (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks.SetSecondaryObjectiveSettings - **INHERITS** -> visual_script_client.pve_common.ClientBattleHUDWidgetSettings (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetSecondaryObjectiveSettings - **DECLARES_METHOD** -> visual_script_client.pve_battle_hud_blocks.SetSecondaryObjectiveSettings._SETTINGS_MODEL (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks.SetEnemyListSettings - **INHERITS** -> visual_script_client.pve_common.ClientBattleHUDWidgetSettings (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetEnemyListSettings - **DECLARES_METHOD** -> visual_script_client.pve_battle_hud_blocks.SetEnemyListSettings._SETTINGS_MODEL (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks.SetPrimaryObjectiveSettings - **INHERITS** -> visual_script_client.pve_common.ClientBattleHUDWidgetSettings (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetPrimaryObjectiveSettings - **DECLARES_METHOD** -> visual_script_client.pve_battle_hud_blocks.SetPrimaryObjectiveSettings._SETTINGS_MODEL (Runtime class dictionary)