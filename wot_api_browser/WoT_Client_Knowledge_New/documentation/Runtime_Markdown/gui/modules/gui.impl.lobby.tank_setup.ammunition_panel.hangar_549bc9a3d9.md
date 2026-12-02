# gui.impl.lobby.tank_setup.ammunition_panel.hangar

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.ammunition_panel.hangar
- **Objects:** 49
- **Updated:** 2026-12-02 11:13:19

## Objects

### gui.impl.lobby.tank_setup.ammunition_panel.hangar

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ActionsFactory", 
    "BaseAmmunitionPanel", 
    "GROUPS_MAP", 
    "HangarAmmunitionGroupsController", 
    "HangarAmmunitionPanel", 
    "ISettingsCore", 
    "OnceOnlyHints", 
    "Sounds", 
    "TankSetupGroupsId", 
    "adisp", 
    "dependency", 
    "playSound"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_controller", 
    "_createAmmunitionGroupsController", 
    "_ctx", 
    "_updateSwitchingProgress", 
    "_vehicle", 
    "changeSelectedSection", 
    "finalize", 
    "getGroupIdBySection", 
    "getSectionsByGroup", 
    "isNewSetupLayoutIndexValid", 
    "onLoading", 
    "update", 
    "updateSection", 
    "updateSectionsWithKeySettings", 
    "updateVehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel._createAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel._updateSwitchingProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.changeSelectedSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSection, selectedSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.getGroupIdBySection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.getSectionsByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.isNewSetupLayoutIndexValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hudGroupID, newLayoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.updateSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.updateSectionsWithKeySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionGroupsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createAmmunitionBlockController", 
    "_getGroups", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionGroupsController._createAmmunitionBlockController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionGroupsController._getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionGroupsController.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_HangarAmmunitionPanel__markHintUsed", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController", 
    "_settingsCore", 
    "onChangeSetupLayoutIndex"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionPanel._HangarAmmunitionPanel__markHintUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionPanel._createAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionPanel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionPanel.onChangeSetupLayoutIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.OnceOnlyHints

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "ACCOUNT_BUTTON_HINT", 
    "ACHIEVEMENTS_HANGAR_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT_SMALL", 
    "AMMUNITION_FILTER_HINT", 
    "ANIMATED_DOGTAG_HANGAR_HINT", 
    "ANIMATED_DOGTAG_PROFILE_HINT", 
    "BADGE_PAGE_NEW_SUFFIX_BADGE_HINT", 
    "BATTLE_MATTERS_ENTRY_POINT_BUTTON_HINT", 
    "BATTLE_MATTERS_FIGHT_BUTTON_HINT", 
    "BATTLE_ROYALE_DYNAMIC_PLATOON_SUB_MODE_HINT", 
    "BATTLE_SESSION_UP_BUTTON_TOURNAMENT_HINT", 
    "BLUEPRINTS_RESEARCH_BUTTON_HINT", 
    "BLUEPRINTS_RESEARCH_CONVERT_BUTTON_HINT", 
    "BLUEPRINTS_SWITCHBUTTON_HINT", 
    "BLUEPRINTS_TECHTREE_CONVERT_BUTTON_HINT", 
    "BLUEPRINT_SCREEN_CONVERT_FRAGMENT_HINT", 
    "C11N_AUTOPROLONGATION_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_BUTTON_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_BUTTON_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_HINT", 
    "C11N_VEHICLE_LIST_HINT", 
    "COMPARE_MODIFICATIONS_PANEL_HINT", 
    "COMPARE_SPECIALIZATION_BUTTON_HINT", 
    "CREW_BOOKS_MENTORING_LICENSE_HINT", 
    "CREW_BOOKS_POST_PROGRESSION_HINT", 
    "CREW_OPERATION_BTN_HINT", 
    "CUSTOMIZATION_SLOTS_HINT", 
    "DOGTAG_HANGAR_HINT", 
    "DOGTAG_PROFILE_HINT", 
    "EPIC_RESERVES_SLOT_HINT", 
    "FALLOUT_QUESTS_TAB", 
    "FL_SCENARIO_HINT", 
    "FL_SCENARIO_HINT_SMALL", 
    "HANGAR_HAVE_NEW_BADGE_HINT", 
    "HANGAR_HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HANGAR_MANUAL_HINT", 
    "HAVE_NEW_BADGE_HINT", 
    "HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HERO_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "HOLD_SHEET_HINT", 
    "MAPS_TRAINING_NEWBIE_HINT", 
    "MODERNIZED_SETUP_TAB_HINT", 
    "MODE_SELECTOR_WIDGETS_BTN_HINT", 
    "NEW_C11N_SECTION_HINT", 
    "OPT_DEV_DRAG_AND_DROP_HINT", 
    "PAUSE_HINT", 
    "PERSONAL_TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "PLATOON_BTN_HINT", 
    "RESEARCH_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "SESSION_STATS_OPEN_BTN_HINT", 
    "SESSION_STATS_SETTINGS_BTN_HINT", 
    "SHOP_TRADE_IN_HINT", 
    "SOUND_BUTTONEX_HINT", 
    "SUMMARY_CUSTOMIZATION_BUTTON_HINT", 
    "SWITCH_EQUIPMENT_AUXILIARY_LOADOUT_HINT", 
    "SWITCH_EQUIPMENT_ESSENTIALS_LOADOUT_HINT", 
    "TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VDAY_DIFFICULTY_HINT", 
    "VEHICLE_C11N_FILTER_HINT", 
    "VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VEHICLE_PREVIEW_MODULES_BUTTON_HINT", 
    "VEHICLE_PREVIEW_POST_PROGRESSION_BUTTON_HINT", 
    "VEH_COMPARE_CONFIG_HINT", 
    "WOTPLUS_HANGAR_HINT", 
    "WOTPLUS_PROFILE_HINT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.Sounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "ENTER", 
    "ENTER_ELITE_VIEW", 
    "GAMEPLAY_SETUP_SWITCH", 
    "MODIFICATION_DESTROY", 
    "MODIFICATION_MOUNT", 
    "SETUP_SWITCH", 
    "STATE_PLACE", 
    "STATE_PLACE_PP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.TankSetupGroupsId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "OPTIONAL_DEVICES_AND_BOOSTERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar.playSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.ammunition_panel.hangar - **IMPORTS** -> adisp (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionPanel - **INHERITS** -> gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionPanel.onChangeSetupLayoutIndex (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionPanel._HangarAmmunitionPanel__markHintUsed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.TankSetupGroupsId - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionGroupsController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionGroupsController - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionGroupsController.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.HangarAmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.OnceOnlyHints - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.getSectionsByGroup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.getGroupIdBySection (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.updateSectionsWithKeySettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel._updateSwitchingProgress (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.updateSection (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.isNewSetupLayoutIndexValid (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.changeSelectedSection (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.BaseAmmunitionPanel.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.Sounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar.ISettingsCore.confirmChanges (Runtime class dictionary)