# gui.game_control.maps_training_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.maps_training_controller
- **Objects:** 217
- **Updated:** 2026-12-02 11:05:25

## Objects

### gui.game_control.maps_training_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/maps_training_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "ArenaType", 
    "BigWorld", 
    "CallbackDataNames", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "FUNCTIONAL_FLAG", 
    "IBattleSessionProvider", 
    "ICustomizationService", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILobbyContext", 
    "IMapsTrainingController", 
    "LOG_ERROR", 
    "MapsTrainingClientSettings", 
    "MapsTrainingController", 
    "MapsTrainingSound", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "REQUEST_COOLDOWN", 
    "absolute_import", 
    "adisp", 
    "condition", 
    "dependency", 
    "event_dispatcher", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_eventBus", 
    "g_replayCtrl", 
    "getVehicleClass", 
    "isCodeValid", 
    "isPlayerAccount", 
    "partial", 
    "typing", 
    "unpackMapsTrainingRewards", 
    "unpackMapsTrainingScenarios", 
    "vehicles"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.CallbackDataNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APPLY_ZOOM", 
    "BW_CHAT2_REPLAY_ACTION_RECEIVED_CALLBACK", 
    "CLIENT_VEHICLE_STATE_GROUP", 
    "DYN_SQUAD_ACCEPT_ACTION_NAME", 
    "DYN_SQUAD_REJECT_ACTION_NAME", 
    "DYN_SQUAD_SEND_ACTION_NAME", 
    "GUN_DAMAGE_SOUND", 
    "HIDE_AUTO_AIM_MARKER", 
    "HIDE_BATTLE_HINT", 
    "HINT_CLOSE", 
    "HINT_COMPLETE", 
    "HINT_HIDE", 
    "HINT_ONHIDED", 
    "HINT_SHOW", 
    "MT_CONFIG_CALLBACK", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "SHOW_AUTO_AIM_MARKER", 
    "SHOW_BATTLE_HINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.game_control.maps_training_controller.EVENT_BUS_SCOPE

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.maps_training_controller.FUNCTIONAL_FLAG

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### gui.game_control.maps_training_controller.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.game_control.maps_training_controller.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### gui.game_control.maps_training_controller.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Visual Effects, Equipment and Consumables

### gui.game_control.maps_training_controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.game_control.maps_training_controller.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.game_control.maps_training_controller.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Damage and Destruction, Equipment and Consumables

### gui.game_control.maps_training_controller.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.game_control.maps_training_controller.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IGlobalListener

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.maps_training_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IGlobalListener"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables, Events and Handlers

### gui.game_control.maps_training_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IGlobalListener"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables, Events and Handlers

### gui.game_control.maps_training_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IGlobalListener"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.maps_training_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IGlobalListener"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.maps_training_controller.IItemsCache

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.maps_training_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.game_control.maps_training_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.game_control.maps_training_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.maps_training_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.maps_training_controller.IMapsTrainingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "getConfig", 
    "getPageCtx", 
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle", 
    "isMapsTrainingEnabled", 
    "isMapsTrainingPrbActive", 
    "isValid", 
    "onEnter", 
    "onExit", 
    "onUpdated", 
    "preferences", 
    "requestInitialDataFromServer", 
    "reset", 
    "selectMapsTrainingMode", 
    "selectRandomMode", 
    "setExitSoundState", 
    "setSelectedMap", 
    "setSelectedTeam", 
    "setSelectedVehicle", 
    "showMapsTrainingQueue", 
    "updateSelectedVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IMapsTrainingController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.maps_training_controller.IMapsTrainingController.getPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IMapsTrainingController.getSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IMapsTrainingController.getSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IMapsTrainingController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.maps_training_controller.IMapsTrainingController.isMapsTrainingEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IMapsTrainingController.isMapsTrainingPrbActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IMapsTrainingController.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IMapsTrainingController.onEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IMapsTrainingController.onExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IMapsTrainingController.preferences

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IMapsTrainingController.requestInitialDataFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Client-Server Communication, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IMapsTrainingController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IMapsTrainingController.selectMapsTrainingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IMapsTrainingController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IMapsTrainingController.setExitSoundState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IMapsTrainingController.setSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IMapsTrainingController.setSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.IMapsTrainingController.setSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.maps_training_controller.IMapsTrainingController.showMapsTrainingQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.game_control.maps_training_controller.IMapsTrainingController.updateSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.maps_training_controller.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingClientSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "load", 
    "resetSessionFilters", 
    "save"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingClientSettings.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingClientSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingClientSettings.resetSessionFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingClientSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingClientSettings.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingClientSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "_MapsTrainingController__clear", 
    "_MapsTrainingController__itemsCache", 
    "_MapsTrainingController__onC11nVisibilityChanged", 
    "_MapsTrainingController__onSelectVehicleInHangar", 
    "_MapsTrainingController__onServerSettingChanged", 
    "_MapsTrainingController__parseConfiguration", 
    "_MapsTrainingController__processConfiguration", 
    "_MapsTrainingController__restoreConfigFromReplay", 
    "_UNDEFINED_VALUE", 
    "_hideVehicle", 
    "_showVehicle", 
    "c11nService", 
    "fini", 
    "getConfig", 
    "getPageCtx", 
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle", 
    "ifEnabled", 
    "ifMapsTrainingPrbActive", 
    "init", 
    "isMapsTrainingEnabled", 
    "isMapsTrainingPrbActive", 
    "isValid", 
    "lobbyContext", 
    "onAccountBecomeNonPlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onEnter", 
    "onExit", 
    "onLobbyInited", 
    "preferences", 
    "requestInitialDataFromServer", 
    "reset", 
    "selectMapsTrainingMode", 
    "selectRandomMode", 
    "sessionProvider", 
    "setExitSoundState", 
    "setSelectedMap", 
    "setSelectedTeam", 
    "setSelectedVehicle", 
    "showMapsTrainingQueue", 
    "updateSelectedVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IMapsTrainingController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__onC11nVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inCustomisation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Detection and Visibility, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__onSelectVehicleInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__parseConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configuration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__processConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, code, errStr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__restoreConfigFromReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.game_control.maps_training_controller.MapsTrainingController._hideVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.maps_training_controller.MapsTrainingController._showVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.maps_training_controller.MapsTrainingController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.maps_training_controller.MapsTrainingController.getPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.getSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.getSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.maps_training_controller.MapsTrainingController.ifEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.ifMapsTrainingPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.isMapsTrainingEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.isMapsTrainingPrbActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.onEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.onExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.preferences

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.requestInitialDataFromServer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Client-Server Communication, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.selectMapsTrainingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.setExitSoundState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.setSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.setSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingController.setSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.maps_training_controller.MapsTrainingController.showMapsTrainingQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.game_control.maps_training_controller.MapsTrainingController.updateSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.maps_training_controller.MapsTrainingSound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "COMPLETE_ITEM", 
    "ENTER_EVENT", 
    "EXIT_EVENT", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "HANGAR_GROUP", 
    "HANGAR_STATE", 
    "MAP_CHOICE_ENTER", 
    "MAP_CHOICE_EXIT", 
    "onSelectedMap"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.MapsTrainingSound.onSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isSelected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.maps_training_controller.MapsTrainingSound"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.REQUEST_COOLDOWN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 86, 
  "attribute_names": [
    "ABILITIES", 
    "ANONYMIZER", 
    "APPLY_ADDITIONAL_XP", 
    "BADGES", 
    "BLUEPRINTS_CONVERT_SALE", 
    "BPF_COMMAND", 
    "BPF_SEEN", 
    "BUY_BATTLE_PASS", 
    "BUY_BATTLE_PASS_LEVELS", 
    "CALL_GM_METHOD", 
    "CHANGE_EVENT_ENQUEUE_DATA", 
    "CLIENT_LOG_UX_DATA_COOLDOWN", 
    "CLIENT_LOG_XMPP_DATA_COOLDOWN", 
    "CMD_BUY_VEHICLE", 
    "CMD_CHALLENGES_CHEAT", 
    "CMD_CHALLENGE_ACTIVATE", 
    "CMD_CHALLENGE_RESTART", 
    "CMD_CHALLENGE_SURRENDER", 
    "CMD_EASY_TANK_EQUIP_APPLY", 
    "CMD_EQUIP_OPT_DEVS_SEQUENCE", 
    "CMD_EQUIP_TMAN", 
    "CMD_EXCHANGE", 
    "CMD_FREE_XP_CONV", 
    "CMD_PET_SYSTEM_ADD_SYNERGY", 
    "CMD_PET_SYSTEM_BUY_PET", 
    "CMD_PET_SYSTEM_INTERACT_WITH_EVENT", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET_BONUS", 
    "CMD_PET_SYSTEM_SELECT_PET_NAME", 
    "CMD_PET_SYSTEM_SELECT_PET_STATE_BEHAVIOR", 
    "CMD_REMOVE_ONBOARDING", 
    "CMD_SELLING", 
    "CMD_TMAN_RESTORE", 
    "COMPLEX_OPERATION", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "DISMOUNT_ENHANCEMENT", 
    "EQUIP_ENHANCEMENT", 
    "EQUIP_OPTDEV", 
    "FILL_ALL_TANKMEN_SKILLS", 
    "FLUSH_RELATIONS", 
    "FL_REWARD", 
    "GM_KEEP_ALIVE", 
    "LOOTBOX", 
    "LOOTBOX_REROLL", 
    "MAKE_DENUNCIATION", 
    "MAPS_TRAINING_INITIAL_CONFIGURATION", 
    "NATION_CHANGE", 
    "PAWN_FREE_AWARD_LIST", 
    "PLAYERS_GLOBAL_RATING", 
    "PLAYER_CLAN_INFO", 
    "PLAYER_DOSSIER", 
    "PLAYER_GLOBAL_RATING", 
    "POST_PROGRESSION_BASE", 
    "POST_PROGRESSION_CELL", 
    "PREBATTLE_CREATION", 
    "PREBATTLE_INVITES", 
    "PREBATTLE_JOIN", 
    "PREBATTLE_NOT_READY", 
    "PREBATTLE_TEAM_NOT_READY", 
    "PREFERRED_MAPS", 
    "RECEIVE_OFFER_GIFT", 
    "RECEIVE_OFFER_GIFT_MULTIPLE", 
    "REPAIR_VEHICLE", 
    "REQUEST_CHAT_TOKEN", 
    "REQUEST_TOKEN", 
    "REQUEST_WEB_TOKEN", 
    "RESET_ALL_TANKMEN_SKILLS", 
    "RUN_QUEST", 
    "SEND_INVITATION_COOLDOWN", 
    "SET_ACHIEVEMENTS20_LAYOUT", 
    "SET_OFFER_BANNER_SEEN", 
    "SET_VIVOX_PRESENCE", 
    "SINGLE_TOKEN", 
    "SYNC_GIFTS", 
    "TANKMAN_RESPECIALIZE", 
    "UNIT_BROWSER_REFRESH", 
    "UNIT_CHANGE_FLAGS", 
    "UNIT_SET_READY", 
    "UNIT_UPDATE_EXTRAS", 
    "UPDATE_IN_BATTLE_PLAYER_RELATIONS", 
    "VEHICLE_BAN_SELECTION", 
    "VEHICLE_IN_BATTLE_SWITCH", 
    "WATCH_REPLAY"
  ], 
  "bases": []
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.condition

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.game_control.maps_training_controller.g_replayCtrl

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    {
      "name": "_BattleReplay__replayCtrl", 
      "type": "BigWorld.WGReplayController"
    }, 
    {
      "name": "_BattleReplay__cameraMatrixBeforeRewind", 
      "type": "Math.Matrix"
    }, 
    {
      "name": "_BattleReplay__playbackSpeedModifiersStr", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_BattleReplay__updateGunOnTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__warpTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "onCommandReceived", 
      "type": "Event.Event"
    }, 
    {
      "name": "_BattleReplay__playerDatabaseID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__wasKillCamActived", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__playbackSpeedModifiers", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_BattleReplay__fileName", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_BattleReplay__playList", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_BattleReplay__lastObservedVehicleID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__isAutoRecordingEnabled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__equipmentId", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__isFinished", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onAmmoSettingChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "onStopped", 
      "type": "Event.Event"
    }, 
    {
      "name": "_BattleReplay__previousPeriod", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "replayTimeout", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__playbackSpeedIdx", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__aoi", 
      "type": "BattleReplay.SimulatedAoI"
    }, 
    {
      "name": "_BattleReplay__isChatPlaybackEnabled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__quitAfterStop", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__gunWasLockedBeforePause", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__enableTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__isFinishAfterKillCamEnds", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onServerAimChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_BattleReplay__arenaPeriod", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__arenaStartTime", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__savedPlaybackSpeedIdx", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__replayDir", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_BattleReplay__serverSettings", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_BattleReplay__rewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__isMenuShowed", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__isPlayingPlayList", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__ctrlModeBeforeRewind", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__originalPickleLoads", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__settings", 
      "type": "ResMgr.DataSection"
    }, 
    {
      "name": "_BattleReplay__isVehicleChanging", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.game_control.maps_training_controller.getVehicleClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.maps_training_controller.isCodeValid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.maps_training_controller.unpackMapsTrainingRewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.maps_training_controller.unpackMapsTrainingScenarios

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (scenarios)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- gui.game_control.maps_training_controller.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.maps_training_controller - **EXPOSES_RUNTIME_INSTANCE** -> BattleReplay.BattleReplay (Instance found in module global namespace)
- gui.game_control.maps_training_controller - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.game_control.maps_training_controller.MapsTrainingController - **INHERITS** -> skeletons.gui.game_control.IMapsTrainingController (Runtime class __bases__)
- gui.game_control.maps_training_controller.MapsTrainingController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.fini (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.onEnter (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.ifEnabled (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__processConfiguration (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_PROPERTY** -> gui.game_control.maps_training_controller.MapsTrainingController.preferences (Runtime property descriptor)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__restoreConfigFromReplay (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.init (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.getConfig (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_PROPERTY** -> gui.game_control.maps_training_controller.MapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__onC11nVisibilityChanged (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.isValid (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.ifMapsTrainingPrbActive (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_PROPERTY** -> gui.game_control.maps_training_controller.MapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.onDisconnected (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController._hideVehicle (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.onLobbyInited (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__clear (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.reset (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController._showVehicle (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.onExit (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__onSelectVehicleInHangar (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__onServerSettingChanged (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController._MapsTrainingController__parseConfiguration (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingClientSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.maps_training_controller.MapsTrainingClientSettings - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingClientSettings.load (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingClientSettings - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingClientSettings.resetSessionFilters (Runtime class dictionary)
- gui.game_control.maps_training_controller.MapsTrainingClientSettings - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingClientSettings.save (Runtime class dictionary)
- gui.game_control.maps_training_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.maps_training_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.maps_training_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.maps_training_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.maps_training_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.maps_training_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.maps_training_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.maps_training_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.maps_training_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.maps_training_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.maps_training_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.maps_training_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.maps_training_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.maps_training_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.maps_training_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.maps_training_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.maps_training_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.maps_training_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.maps_training_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.maps_training_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.maps_training_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.maps_training_controller - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.game_control.maps_training_controller.CallbackDataNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.maps_training_controller.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.game_control.maps_training_controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.maps_training_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.maps_training_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.maps_training_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.maps_training_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.maps_training_controller.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.maps_training_controller - **IMPORTS** -> adisp (Runtime module namespace reference)
- gui.game_control.maps_training_controller.IMapsTrainingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.game_control.maps_training_controller.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IMapsTrainingController.isValid (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.game_control.maps_training_controller.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IMapsTrainingController.reset (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.game_control.maps_training_controller.IMapsTrainingController.preferences (Runtime property descriptor)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IMapsTrainingController.onExit (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IMapsTrainingController.onEnter (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IMapsTrainingController.getConfig (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.game_control.maps_training_controller.IMapsTrainingController - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.game_control.maps_training_controller - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.game_control.maps_training_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.maps_training_controller.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.buyItems (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.fini (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.createCtx (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getStyles (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.init (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getPaints (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getItems (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_PROPERTY** -> gui.game_control.maps_training_controller.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_PROPERTY** -> gui.game_control.maps_training_controller.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getCtx (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.game_control.maps_training_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.ICustomizationService.sellItem (Runtime class dictionary)
- gui.game_control.maps_training_controller - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.game_control.maps_training_controller - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- gui.game_control.maps_training_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.maps_training_controller.MapsTrainingSound - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.maps_training_controller.MapsTrainingSound - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.MapsTrainingSound.onSelectedMap (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.maps_training_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.maps_training_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.maps_training_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.start (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.maps_training_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.maps_training_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.maps_training_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.game_control.maps_training_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.maps_training_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.game_control.maps_training_controller.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.maps_training_controller - **IMPORTS** -> Event (Runtime module namespace reference)