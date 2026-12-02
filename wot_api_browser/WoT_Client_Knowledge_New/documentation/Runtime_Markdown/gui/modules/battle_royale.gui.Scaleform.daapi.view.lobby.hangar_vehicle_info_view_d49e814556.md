# battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view
- **Objects:** 111
- **Updated:** 2026-12-02 10:57:34

## Objects

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_vehicle_info_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BATTLE_ROYALE_VEHICLE_INFO_SOUND_SPACE", 
    "BattleRoyaleVehicleInfoMeta", 
    "CachedBlur", 
    "CommandMapping", 
    "FUNCTIONAL_FLAG", 
    "HangarVehicleInfo", 
    "HangarVehicleModulesConfigurator", 
    "IBattleRoyaleController", 
    "IGlobalListener", 
    "IItemsCache", 
    "R", 
    "VehicleModulesConfiguratorCmp", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "br_helpers", 
    "dependency", 
    "g_currentVehicle", 
    "getTypeBigIconPath", 
    "logging", 
    "text_styles"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BATTLE_ROYALE_VEHICLE_INFO_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BattleRoyaleVehicleInfoMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setDataS", 
    "onClose"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

**Additional Topics:** Vehicles

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BattleRoyaleVehicleInfoMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BattleRoyaleVehicleInfoMeta"
}

**Additional Topics:** Vehicles

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BattleRoyaleVehicleInfoMeta.onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BattleRoyaleVehicleInfoMeta"
}

**Additional Topics:** Vehicles

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_CachedBlur__updateRects", 
    "addRect", 
    "changeRect", 
    "config", 
    "disable", 
    "enable", 
    "enabled", 
    "fini", 
    "removeRect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur._CachedBlur__updateRects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.addRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blurRect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.changeRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rectId, blurRect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.removeRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rectId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_HangarVehicleInfo__battleRoyaleController", 
    "_HangarVehicleInfo__itemsCache", 
    "_HangarVehicleInfo__onBattleRoyaleEnabledChanged", 
    "_dispose", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "getSelectedVehicle", 
    "onClose", 
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattleRoyaleVehicleInfoMeta.BattleRoyaleVehicleInfoMeta", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Hangar and Garage, Vehicles

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo._HangarVehicleInfo__onBattleRoyaleEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo"
}

**Additional Topics:** Hangar and Garage, Vehicles

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo"
}

**Additional Topics:** Hangar and Garage, Vehicles

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo"
}

**Additional Topics:** Hangar and Garage, Vehicles

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo"
}

**Additional Topics:** Hangar and Garage, Vehicles

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo.onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo"
}

**Additional Topics:** Hangar and Garage, Vehicles

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo"
}

**Additional Topics:** Hangar and Garage, Vehicles

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo"
}

**Additional Topics:** Hangar and Garage, Vehicles

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_HangarVehicleModulesConfigurator__INITIAL_LEVEL", 
    "_HangarVehicleModulesConfigurator__itemsCache", 
    "_canBeShown", 
    "_getHighlightedModules", 
    "_getItem", 
    "_isModuleSelected", 
    "_recreate", 
    "_setCurrentLevel", 
    "_syncVehicle", 
    "_updateColumns", 
    "getAvailableLevel", 
    "setAvailableLevel", 
    "setVehicle"
  ], 
  "bases": [
    "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp"
  ]
}

**Additional Topics:** Hangar and Garage

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._canBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, level, unlocks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator"
}

**Additional Topics:** Hangar and Garage

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._getHighlightedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator"
}

**Additional Topics:** Hangar and Garage

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator"
}

**Additional Topics:** Hangar and Garage

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._isModuleSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator"
}

**Additional Topics:** Hangar and Garage

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._recreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator"
}

**Additional Topics:** Hangar and Garage

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._setCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator"
}

**Additional Topics:** Hangar and Garage

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._syncVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator"
}

**Additional Topics:** Hangar and Garage

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._updateColumns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator"
}

**Additional Topics:** Hangar and Garage

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator.getAvailableLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator"
}

**Additional Topics:** Hangar and Garage

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator.setAvailableLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator"
}

**Additional Topics:** Hangar and Garage

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator"
}

**Additional Topics:** Hangar and Garage

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache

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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.R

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

**Additional Topics:** XML and Game Configuration

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_canBeShown", 
    "_dispose", 
    "_getHighlightedModules", 
    "_getItem", 
    "_init", 
    "_installModule", 
    "_isModuleSelected", 
    "_mayInstallModuleOnCurrentVehicle", 
    "_recreate", 
    "_refresh", 
    "_sendUpdate", 
    "_setCurrentLevel", 
    "_syncVehicle", 
    "_updateColumns", 
    "_updateLinks", 
    "getAvailableLevel", 
    "onClick", 
    "setAvailableLevel", 
    "setVehicle"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehModulesConfiguratorCmpMeta.VehModulesConfiguratorCmpMeta"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._canBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, level, unlocks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._getHighlightedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._installModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._isModuleSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._mayInstallModuleOnCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._recreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._sendUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updatedIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._setCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._syncVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._updateColumns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._updateLinks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp.getAvailableLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, columnIdx, moduleIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp.setAvailableLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view._logger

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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.getTypeBigIconPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehModulesConfiguratorCmpMeta.VehModulesConfiguratorCmpMeta (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._updateLinks (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp.onClick (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._init (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._mayInstallModuleOnCurrentVehicle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._isModuleSelected (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._getItem (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._dispose (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._canBeShown (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._syncVehicle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp.setVehicle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._recreate (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._updateColumns (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp.setAvailableLevel (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._getHighlightedModules (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._setCurrentLevel (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp.getAvailableLevel (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._refresh (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._sendUpdate (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._installModule (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view - **IMPORTS** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view - **IMPORTS** -> logging (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener.startGlobalListening (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo - **INHERITS** -> gui.Scaleform.daapi.view.meta.BattleRoyaleVehicleInfoMeta.BattleRoyaleVehicleInfoMeta (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo.getSelectedVehicle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo.onClose (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo.onPrbEntitySwitching (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo._populate (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo._onRegisterFlashComponent (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo._dispose (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo._HangarVehicleInfo__onBattleRoyaleEnabledChanged (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.addRect (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.enable (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.removeRect (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur - **DECLARES_PROPERTY** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.enabled (Runtime property descriptor)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.fini (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.disable (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.changeRect (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur - **DECLARES_PROPERTY** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.config (Runtime property descriptor)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BattleRoyaleVehicleInfoMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BattleRoyaleVehicleInfoMeta - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BattleRoyaleVehicleInfoMeta.onClose (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BattleRoyaleVehicleInfoMeta - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BattleRoyaleVehicleInfoMeta.as_setDataS (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache - **DECLARES_PROPERTY** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache - **DECLARES_PROPERTY** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.items (Runtime property descriptor)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache - **DECLARES_PROPERTY** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.update (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.fini (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.init (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.onDisconnected (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator - **INHERITS** -> battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._updateColumns (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator.setAvailableLevel (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._getHighlightedModules (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._isModuleSelected (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._setCurrentLevel (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._getItem (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator.getAvailableLevel (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._syncVehicle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._canBeShown (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator.setVehicle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._recreate (Runtime class dictionary)