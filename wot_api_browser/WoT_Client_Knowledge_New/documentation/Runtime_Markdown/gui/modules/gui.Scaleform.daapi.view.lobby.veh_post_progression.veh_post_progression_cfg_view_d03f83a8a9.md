# gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view
- **Objects:** 70
- **Updated:** 2026-12-02 11:02:22

## Objects

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_cfg_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ActionsFactory", 
    "HANGAR_ALIASES", 
    "IHeroTankController", 
    "IItemsCache", 
    "IVehicleComparisonBasket", 
    "PP_VIEW_SOUND_SPACE", 
    "VehiclePostProgressionCfgView", 
    "VehiclePostProgressionViewMeta", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_postProgressionVehicle", 
    "getDataVO", 
    "getLobbyStateMachine", 
    "getTitleVO", 
    "iterVehTypeCDsInNationGroup", 
    "selectVehicleInHangar", 
    "showVehicleHubModules", 
    "showVehicleHubOverview"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.HANGAR_ALIASES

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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getCurrentFromBoxes", 
    "getCurrentRelatedURL", 
    "getCurrentShopUrl", 
    "getCurrentTankCD", 
    "getCurrentTankCrew", 
    "getCurrentTankStyleId", 
    "getCurrentVehicleName", 
    "getRandomTankCD", 
    "isEnabled", 
    "onInteractive", 
    "onUpdated", 
    "setDebugTankCD", 
    "setEnabled", 
    "setInteractive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.getCurrentFromBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.getCurrentRelatedURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.getCurrentShopUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.getCurrentTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.getCurrentTankCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.getCurrentTankStyleId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.getCurrentVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.getRandomTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.setDebugTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, debugTankCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.setInteractive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.PP_VIEW_SOUND_SPACE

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
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_PROGRESSION_INJECT_ALIAS", 
    "_VehiclePostProgressionCfgView__cmpBasket", 
    "_VehiclePostProgressionCfgView__heroTanks", 
    "_VehiclePostProgressionCfgView__itemsCache", 
    "_VehiclePostProgressionCfgView__onCmpBasketChange", 
    "_VehiclePostProgressionCfgView__onGoBackAction", 
    "_VehiclePostProgressionCfgView__onResearchAction", 
    "_addListeners", 
    "_checkNationChange", 
    "_getDiffVehicle", 
    "_getModVehicle", 
    "_getVehicle", 
    "_removeListeners", 
    "_updateData", 
    "_updateTitle", 
    "compareVehicle", 
    "demountAllPairs", 
    "goToVehicleView"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._VehiclePostProgressionCfgView__onCmpBasketChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._VehiclePostProgressionCfgView__onGoBackAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._VehiclePostProgressionCfgView__onResearchAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView"
}

**Additional Topics:** Progression and Economy

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._checkNationChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._getDiffVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._getModVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._updateTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView.compareVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView.demountAllPairs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView.goToVehicleView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "compareVehicle", 
    "goToVehicleView"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionViewMeta.compareVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionViewMeta"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionViewMeta.goToVehicleView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionViewMeta"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.g_clientUpdateManager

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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.getDataVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, freeExp, goToVehicleAllowed)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.getTitleVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.iterVehTypeCDsInNationGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (requestVehTypeCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.selectVehicleInHangar

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.showVehicleHubModules

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.showVehicleHubOverview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewMeta.VehiclePostProgressionViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView.demountAllPairs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._updateTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._VehiclePostProgressionCfgView__onCmpBasketChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView.compareVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView.goToVehicleView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._getModVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._getDiffVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._checkNationChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._VehiclePostProgressionCfgView__onResearchAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionCfgView._VehiclePostProgressionCfgView__onGoBackAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionViewMeta.compareVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.VehiclePostProgressionViewMeta.goToVehicleView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.getCurrentFromBoxes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.getCurrentRelatedURL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.getCurrentTankStyleId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.getRandomTankCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.getCurrentShopUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.setDebugTankCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.setEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.getCurrentVehicleName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.getCurrentTankCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.setInteractive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_cfg_view.IHeroTankController.getCurrentTankCD (Runtime class dictionary)