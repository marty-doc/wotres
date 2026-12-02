# gui.Scaleform.daapi.view.lobby.tank_setup

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.tank_setup
- **Objects:** 137
- **Updated:** 2026-12-02 11:02:11

## Objects

### gui.Scaleform.daapi.view.lobby.tank_setup

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "BattleAbilityItemContextMenu", 
    "BattleAbilitySlotContextMenu", 
    "BattleBoosterItemContextMenu", 
    "BattleBoosterSlotContextMenu", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "ComponentSettings", 
    "ConsumableItemContextMenu", 
    "ConsumableSlotContextMenu", 
    "EVENT_BUS_SCOPE", 
    "HANGAR_ALIASES", 
    "HangarBattleAbilitySlotContextMenu", 
    "HangarBattleBoosterSlotContextMenu", 
    "HangarConsumableSlotContextMenu", 
    "HangarOptDeviceSlotContextMenu", 
    "HangarShellItemContextMenu", 
    "OptDeviceItemContextMenu", 
    "OptDeviceSlotContextMenu", 
    "PackageBusinessHandler", 
    "ShellItemContextMenu", 
    "VIEW_ALIAS", 
    "VehModuleItemContextMenu", 
    "ViewSettings", 
    "WindowLayer", 
    "_TankSetupBusinessHandler", 
    "absolute_import", 
    "ammunition_setup_vehicle", 
    "ammunition_setup_view", 
    "ammunition_setup_view_adaptor", 
    "ammunition_setup_view_veh_params", 
    "app_settings", 
    "context_menu", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "states"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilityItemContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getVehicleItems", 
    "_initFlashValues", 
    "_isVisible", 
    "_sqGen"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseEquipmentItemContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilityItemContextMenu._getVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilityItemContextMenu"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilityItemContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilityItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilityItemContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilityItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilitySlotContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getVehicleItems", 
    "_initFlashValues", 
    "_isVisible", 
    "_sqGen", 
    "takeOff"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseEquipmentSlotContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilitySlotContextMenu._getVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilitySlotContextMenu"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilitySlotContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilitySlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilitySlotContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilitySlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilitySlotContextMenu.takeOff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilitySlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterItemContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleBoosterItemContextMenu__sqGen", 
    "_getVehicleItems", 
    "_isVisible", 
    "buyMore", 
    "select"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterItemContextMenu._getVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterItemContextMenu"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterItemContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterItemContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterItemContextMenu.buyMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterItemContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterItemContextMenu.select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterItemContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BattleBoosterSlotContextMenu__sqGen", 
    "_getVehicleItems", 
    "_isVisible", 
    "buyMore", 
    "takeOff", 
    "unload"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu._getVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu.buyMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu.takeOff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.CONTEXT_MENU_HANDLER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ComponentSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getCopyVehicle", 
    "_getOptionCustomData", 
    "_getVehicleItems", 
    "_initFlashValues", 
    "_sqGen", 
    "buyMore"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseEquipmentItemContextMenu"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu._getCopyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu._getVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu.buyMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getOptionCustomData", 
    "_getVehicleItems", 
    "_initFlashValues", 
    "_sqGen", 
    "buyMore", 
    "takeOff", 
    "unload"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseEquipmentSlotContextMenu"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu._getVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu.buyMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu.takeOff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.HANGAR_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "ALERT_MESSAGE_BLOCK", 
    "AMMUNITION_PANEL", 
    "AMMUNITION_PANEL_INJECT", 
    "AMMUNITION_SETUP_VIEW_INJECT", 
    "AMMUNITION_SETUP_VIEW_VEHICLE_PARAMS", 
    "BATTLEPASS_TANK_CAROUSEL", 
    "BATTLE_MATTERS_ENTRY_POINT", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CAROUSEL_EVENT_ENTRY_HOLDER", 
    "CHALLENGES_EVENT_BANNER", 
    "CREW_PANEL_INJECT", 
    "EPICBATTLE_TANK_CAROUSEL", 
    "EPIC_PRIME_TIME", 
    "EPIC_WIDGET", 
    "EVENT_BAN_INFO_COMPONENT", 
    "EVENT_COINS_COMPONENT", 
    "EVENT_CREW_BOOSTER_COMPONENT", 
    "EVENT_CREW_HEALING_COMPONENT", 
    "EVENT_QUESTS_COMPONENT", 
    "EVENT_TANK_RENT_COMPONENT", 
    "HE20_EVENT_ENTRY_POINT", 
    "HEADER", 
    "LIVE_OPS_WEB_EVENTS_ENTRY_POINT", 
    "MAPBOX_TANK_CAROUSEL", 
    "PERSONAL_RESERVES_WIDGET_INJECT", 
    "PLAYER_SATISFACTION_WIDGET", 
    "POST_PROGRESSION_CMP_INJECT", 
    "POST_PROGRESSION_INJECT", 
    "POST_PROGRESSION_VEHICLE_PARAMS", 
    "POST_PROGRESSION_VIEW", 
    "PRESTIGE_PROGRESS_WIDGET", 
    "PROGRESSIVE_REWARD_WIDGET", 
    "RANKED_PRIME_TIME", 
    "RANKED_TANK_CAROUSEL", 
    "RANKED_WIDGET", 
    "RESEARCH_PANEL", 
    "RESOURCE_WELL_EVENT_BANNER", 
    "SENIORITY_AWARDS_EVENT_BANNER", 
    "STRONGHOLD_EVENT_BANNER", 
    "TANK_CAROUSEL", 
    "TANK_CAROUSEL_UI", 
    "VEHICLE_PARAMETERS", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_MIXED", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NEGATIVE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NONE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_POSITIVE", 
    "VEH_PARAM_RENDERER_STATE_ADVANCED", 
    "VEH_PARAM_RENDERER_STATE_EXTRA", 
    "VEH_PARAM_RENDERER_STATE_LINE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_BOTTOM", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_doPutOnAction", 
    "_getCopyVehicle", 
    "_getVehicleItems", 
    "_initFlashValues", 
    "_isVisible", 
    "_putOnAction", 
    "_sqGen", 
    "takeOff"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseHangarEquipmentSlotContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu._doPutOnAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu._getCopyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu._getVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu._putOnAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu.takeOff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_HangarBattleBoosterSlotContextMenu__unloadAction", 
    "_doPutOnAction", 
    "_getVehicleItems", 
    "_isVisible", 
    "_sqGen", 
    "buyMore", 
    "takeOffFromSlot", 
    "unload"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseHangarEquipmentSlotContextMenu"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu._HangarBattleBoosterSlotContextMenu__unloadAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu._doPutOnAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu._getVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu.buyMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu.takeOffFromSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_doPutOnAction", 
    "_getOptionCustomData", 
    "_getVehicleItems", 
    "_initFlashValues", 
    "_putOnAction", 
    "_sqGen", 
    "_unloadAction", 
    "buyMore", 
    "takeOffFromSlot", 
    "unload"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseHangarEquipmentSlotContextMenu"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu._doPutOnAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu._getVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu._putOnAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu._unloadAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu.buyMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu.takeOffFromSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_deconstruct", 
    "_demountProcess", 
    "_doPutOnAction", 
    "_getVehicleItems", 
    "_initFlashValues", 
    "_isVisible", 
    "_putOnAction", 
    "_sqGen", 
    "_upgradeEquipment", 
    "_wotPlusController", 
    "deconstruct", 
    "demount", 
    "demountFromSetup", 
    "demountFromSetups", 
    "destroy"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseHangarEquipmentSlotContextMenu"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu._deconstruct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu._demountProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu._doPutOnAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu._getVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu._putOnAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu._upgradeEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu.deconstruct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu.demount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu.demountFromSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu.demountFromSetups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_applyShellCounts", 
    "_doPutOnAction", 
    "_getVehicleItems", 
    "_initFlashValues", 
    "_isVisible", 
    "_postProcessLayoutAfterSwap", 
    "_putOnAction", 
    "_sqGen"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseHangarEquipmentSlotContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu._applyShellCounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu._doPutOnAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu._getVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu._postProcessLayoutAfterSwap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu._putOnAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceItemContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getVehicleItems", 
    "_initFlashValues", 
    "_sqGen", 
    "_upgradeEquipment"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseEquipmentItemContextMenu"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceItemContextMenu._getVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceItemContextMenu"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceItemContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceItemContextMenu._upgradeEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceItemContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_getVehicleItems", 
    "_initFlashValues", 
    "_isVisible", 
    "_sqGen", 
    "_upgradeEquipment", 
    "_wotPlusController", 
    "deconstruct", 
    "demount", 
    "demountFromSetup", 
    "demountFromSetups", 
    "destroy", 
    "takeOff", 
    "unload"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseEquipmentSlotContextMenu"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu._getVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu._upgradeEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu.deconstruct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu.demount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu.demountFromSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu.demountFromSetups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu.takeOff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_PackageBusinessHandler__counter", 
    "_PackageBusinessHandler__getContainer", 
    "_PackageBusinessHandler__loadViewHandler", 
    "_app", 
    "_appNS", 
    "_listeners", 
    "_scope", 
    "bringViewToFront", 
    "findViewByAlias", 
    "findViewByName", 
    "fini", 
    "getAppNS", 
    "getScope", 
    "init", 
    "loadView", 
    "loadViewByCtxEvent", 
    "loadViewBySharedEvent", 
    "loadViewWithDefName", 
    "loadViewWithGenName", 
    "setApp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.bringViewToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.findViewByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.findViewByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.getAppNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.getScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.loadViewByCtxEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.loadViewBySharedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.loadViewWithDefName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.loadViewWithGenName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.setApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ShellItemContextMenu__sqGen", 
    "_getVehicleItems", 
    "_initFlashValues", 
    "_sendPutOnSlotAction", 
    "putOnFirst", 
    "putOnSecond", 
    "putOnThird", 
    "showInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu._getVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu._sendPutOnSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu.putOnFirst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu.putOnSecond

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu.putOnThird

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu.showInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.VehModuleItemContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_VehModuleItemContextMenu__sqGen", 
    "select", 
    "showInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.VehModuleItemContextMenu.select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.VehModuleItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.VehModuleItemContextMenu.showInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.VehModuleItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup._TankSetupBusinessHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.tank_setup.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.tank_setup.getStateMachineRegistrators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.tank_setup.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilityItemContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseEquipmentItemContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilityItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilityItemContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilityItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilityItemContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilityItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilityItemContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.tank_setup - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.tank_setup - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_veh_params (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.tank_setup.ComponentSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseHangarEquipmentSlotContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu._doPutOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu._putOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu.unload (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu._unloadAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu.takeOffFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu.buyMore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarConsumableSlotContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseEquipmentSlotContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu.demountFromSetup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu.deconstruct (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu._upgradeEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu.unload (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu.demountFromSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu.takeOff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceSlotContextMenu.demount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.getScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.loadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.setApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceItemContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseEquipmentItemContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceItemContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceItemContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.OptDeviceItemContextMenu._upgradeEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseHangarEquipmentSlotContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu._doPutOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu._postProcessLayoutAfterSwap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu._putOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarShellItemContextMenu._applyShellCounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseEquipmentSlotContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu.takeOff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu.unload (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu.buyMore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableSlotContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_vehicle (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu.takeOff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu.unload (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterSlotContextMenu.buyMore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseHangarEquipmentSlotContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu._doPutOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu._getCopyVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu.takeOff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleAbilitySlotContextMenu._putOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.VehModuleItemContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.VehModuleItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.VehModuleItemContextMenu.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.VehModuleItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.VehModuleItemContextMenu.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.tank_setup.states (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.tank_setup - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.tank_setup.CONTEXT_MENU_HANDLER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterItemContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterItemContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterItemContextMenu.buyMore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterItemContextMenu.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.BattleBoosterItemContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu.putOnFirst (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu.putOnThird (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu.putOnSecond (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ShellItemContextMenu._sendPutOnSlotAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilitySlotContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseEquipmentSlotContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilitySlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilitySlotContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilitySlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilitySlotContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilitySlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilitySlotContextMenu.takeOff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilitySlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.BattleAbilitySlotContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseEquipmentItemContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu._getCopyVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu.buyMore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.ConsumableItemContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseHangarEquipmentSlotContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu.demount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu.deconstruct (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu._upgradeEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu._putOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu._deconstruct (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu._demountProcess (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu._doPutOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu.demountFromSetup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarOptDeviceSlotContextMenu.demountFromSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseHangarEquipmentSlotContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu._doPutOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu.unload (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu._HangarBattleBoosterSlotContextMenu__unloadAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu.takeOffFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.HangarBattleBoosterSlotContextMenu.buyMore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup - **IMPORTS** -> gui.app_loader.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.tank_setup.ViewSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup._TankSetupBusinessHandler - **INHERITS** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)