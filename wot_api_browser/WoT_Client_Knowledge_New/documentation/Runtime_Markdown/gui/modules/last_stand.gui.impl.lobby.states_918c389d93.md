# last_stand.gui.impl.lobby.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.states
- **Objects:** 275
- **Updated:** 2026-12-02 11:21:00

## Objects

### last_stand.gui.impl.lobby.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "ALL_VEHICLES_SOUND_SPACE", 
    "AccountSettingsKeys", 
    "ArmorState", 
    "BarracksState", 
    "BattleQueueContainerState", 
    "CameraRelatedEvents", 
    "GuiImplViewLobbyState", 
    "HangarState", 
    "HijackTransition", 
    "IAppLoader", 
    "ILSController", 
    "LAST_STAND_HANGAR_ALIASES", 
    "LastStandAllVehiclesState", 
    "LastStandBattleResultsState", 
    "LastStandConsumableLoadoutState", 
    "LastStandEditPlaylistsState", 
    "LastStandHangarState", 
    "LastStandHeroTankPreviewState", 
    "LastStandLoadoutState", 
    "LastStandModeState", 
    "LastStandPreBattleQueueState", 
    "LastStandRewardPathState", 
    "LastStandRootHangarState", 
    "LastStandVehiclePreviewState", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "LootBoxMainState", 
    "ModulesState", 
    "OverviewState", 
    "PostBattleResultsStateMixin", 
    "PreBattleQueueView", 
    "R", 
    "SFViewLobbyState", 
    "ScopeTemplates", 
    "StateFlags", 
    "StatsState", 
    "SubScopeSubLayerState", 
    "TopScopeTopLayerState", 
    "VIEW_ALIAS", 
    "VehSkillTreeState", 
    "VehiclePostProgressionState", 
    "ViewKey", 
    "ViewLobbyState", 
    "ViewSoundExtension", 
    "WeakMethodProxy", 
    "_", 
    "_ConsumablesLoadoutStatePrototype", 
    "_LastStandConsumableLoadoutState", 
    "_LastStandLoadoutConfirmStateProto", 
    "_LastStandLoadoutStateCls", 
    "_LoadoutConfirmStatePrototype", 
    "_LoadoutStatePrototype", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "generateBasicLoadoutStateClasses", 
    "getSettings", 
    "playEnterTankSetupView", 
    "playlists", 
    "prbEntityProperty", 
    "registerStates", 
    "registerTransitions", 
    "setSettings", 
    "showIntroVideo", 
    "showMetaIntroView", 
    "showNarrationWindowView", 
    "time", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.ALL_VEHICLES_SOUND_SPACE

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
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.states.AccountSettingsKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.states.ArmorState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE", 
    "_showVideo", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

**Additional Topics:** Armor and Protection, Equipment and Consumables

### last_stand.gui.impl.lobby.states.ArmorState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ArmorState"
}

**Additional Topics:** Armor and Protection, Equipment and Consumables

### last_stand.gui.impl.lobby.states.ArmorState._showVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ArmorState"
}

**Additional Topics:** Armor and Protection, Equipment and Consumables

### last_stand.gui.impl.lobby.states.ArmorState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ArmorState"
}

**Additional Topics:** Armor and Protection, Equipment and Consumables

### last_stand.gui.impl.lobby.states.BarracksState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.BarracksState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.BarracksState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.BarracksState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.BarracksState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.BarracksState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.BarracksState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.BattleQueueContainerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_BattleQueueContainerState__preventTransitionCheck", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "prbDispatcher", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.BattleQueueContainerState._BattleQueueContainerState__preventTransitionCheck

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.BattleQueueContainerState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.BattleQueueContainerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.BattleQueueContainerState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.BattleQueueContainerState.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.states.BattleQueueContainerState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.BattleQueueContainerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.BattleQueueContainerState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.BattleQueueContainerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.BattleQueueContainerState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.CameraRelatedEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.states.GuiImplViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_focusView", 
    "_getViewLoadCtx", 
    "_getViewLoadParams", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.GuiImplViewLobbyState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.GuiImplViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.GuiImplViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.GuiImplViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.GuiImplViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.GuiImplViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.HangarState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.states.HangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.HangarState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.states.HangarState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.HangarState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.states.HangarState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.HangarState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.states.HijackTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.GuardTransition"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.HijackTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.HijackTransition"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.HijackTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.HijackTransition"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### last_stand.gui.impl.lobby.states.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### last_stand.gui.impl.lobby.states.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.states.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.states.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.states.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.states.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.states.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.states.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.states.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.states.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.states.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.states.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.states.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Progression and Economy

### last_stand.gui.impl.lobby.states.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.states.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.states.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.states.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.states.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.states.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.states.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.states.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.states.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.states.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.states.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.states.LAST_STAND_HANGAR_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LS_BROWSER", 
    "LS_ENTRY_POINT", 
    "LS_HANGAR", 
    "LS_HERO_PREVIEW", 
    "LS_MODULE_INFO", 
    "LS_REWARD_PATH", 
    "LS_VEHICLE_PREVIEW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.states.LastStandAllVehiclesState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_LastStandAllVehiclesState__soundExtension", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.states.LastStandAllVehiclesState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandAllVehiclesState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.states.LastStandAllVehiclesState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandAllVehiclesState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.states.LastStandAllVehiclesState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandAllVehiclesState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.states.LastStandAllVehiclesState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandAllVehiclesState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.states.LastStandBattleResultsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "gui.battle_results.service.PostBattleResultsStateMixin"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandBattleResultsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandBattleResultsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandConsumableLoadoutState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState", 
    "last_stand.gui.impl.lobby.states._LastStandConsumableLoadoutState"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandConsumableLoadoutState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandConsumableLoadoutState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "STATE_ID", 
    "_EditVehiclePlaylistsState__RESTRICTED_EVENTS", 
    "_EditVehiclePlaylistsState__blurCtrl", 
    "_EditVehiclePlaylistsState__handleRestrictedEvent", 
    "_EditVehiclePlaylistsState__handleSwitchEnableFeature", 
    "_EditVehiclePlaylistsState__hangarSpace", 
    "_EditVehiclePlaylistsState__preventTransition", 
    "_EditVehiclePlaylistsState__soundExtension", 
    "_EditVehiclePlaylistsState__vehiclePlaylistsCtrl", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_VEHICLE_PLAYLISTS_BLUR_SETTINGS_KEY", 
    "_getEvents", 
    "_getRestrictions", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState._EditVehiclePlaylistsState__handleRestrictedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState._EditVehiclePlaylistsState__handleSwitchEnableFeature

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState._EditVehiclePlaylistsState__preventTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandHangarState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "registerStates", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.states.LastStandHangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandHangarState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.states.LastStandHangarState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandHangarState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.states.LastStandHangarState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandHangarState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.states.LastStandHangarState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandHangarState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.states.LastStandHangarState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandHangarState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.states.LastStandHangarState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandHangarState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "_prepareExited", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState._prepareExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.states.LastStandLoadoutState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "last_stand.gui.impl.lobby.states._LastStandLoadoutStateCls"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandLoadoutState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandLoadoutState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandLoadoutState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandLoadoutState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandLoadoutState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandLoadoutState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandModeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_isEventPrb", 
    "_registrationTransition", 
    "lsCtrl", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandModeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandModeState._isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.states.LastStandModeState._registrationTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hangar, rewardPath, states)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandModeState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandModeState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "prbEntity", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.LastStandRewardPathState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "getBackNavigationDescription", 
    "getNavigationDescription", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.states.LastStandRewardPathState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandRewardPathState"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.states.LastStandRewardPathState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandRewardPathState"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.states.LastStandRewardPathState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandRewardPathState"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.states.LastStandRewardPathState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandRewardPathState"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.states.LastStandRewardPathState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandRewardPathState"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.states.LastStandRewardPathState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandRewardPathState"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.states.LastStandRewardPathState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandRewardPathState"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Progression and Economy

### last_stand.gui.impl.lobby.states.LastStandRootHangarState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.states.LastStandRootHangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandRootHangarState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.states.LobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_LobbyState__onWindowStatusChanged", 
    "_LobbyState__shouldDisposeView", 
    "_LobbyState__subscribeToWindowChanges", 
    "_LobbyState__unsubscribeFromWindowChanges", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onViewExternallyDestroyed", 
    "addGuardTransition", 
    "addNavigationTransition", 
    "compareParams", 
    "getBackNavigationDescription", 
    "getMachine", 
    "getNavigationDescription", 
    "getViewKey", 
    "goBack", 
    "goTo", 
    "makeTransition", 
    "parentOf", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### last_stand.gui.impl.lobby.states.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.states.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### last_stand.gui.impl.lobby.states.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LobbyStateDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LobbyStateDescription"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LobbyStateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "HANGAR", 
    "MAX", 
    "POST_BATTLE_RESULTS"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.StateFlags"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LootBoxMainState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "getViewKey", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.lootbox_system.states._LootBoxBaseState"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LootBoxMainState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LootBoxMainState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LootBoxMainState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LootBoxMainState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LootBoxMainState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LootBoxMainState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.LootBoxMainState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.LootBoxMainState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.ModulesState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE", 
    "_onEntered", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.ModulesState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ModulesState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.ModulesState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ModulesState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.ModulesState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ModulesState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.OverviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.OverviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.OverviewState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.PostBattleResultsStateMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.states.PreBattleQueueView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_PreBattleQueueView__app", 
    "_PreBattleQueueView__fillCommonInfo", 
    "_PreBattleQueueView__fillSelectedDifficulty", 
    "_PreBattleQueueView__fillSelectedVehicle", 
    "_PreBattleQueueView__getSelectedDifficultyLevel", 
    "_PreBattleQueueView__onDifficultyLevelChanged", 
    "_PreBattleQueueView__onEscape", 
    "_PreBattleQueueView__onExitBattleButtonClick", 
    "_PreBattleQueueView__onMoveSpace", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_appLoader", 
    "_difficultyLevelCtrl", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "_itemsCache", 
    "_loadModel", 
    "_lsMissionsCtrl", 
    "_onLoading", 
    "createToolTipContent", 
    "onUnitFlagsChanged", 
    "viewModel"
  ], 
  "bases": [
    "last_stand.gui.impl.lobby.base_view.BaseView"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.PreBattleQueueView._PreBattleQueueView__app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.states.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.PreBattleQueueView._PreBattleQueueView__fillCommonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.PreBattleQueueView._PreBattleQueueView__fillSelectedDifficulty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.PreBattleQueueView._PreBattleQueueView__fillSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking, Vehicles

### last_stand.gui.impl.lobby.states.PreBattleQueueView._PreBattleQueueView__getSelectedDifficultyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.PreBattleQueueView._PreBattleQueueView__onDifficultyLevelChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.PreBattleQueueView._PreBattleQueueView__onEscape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.PreBattleQueueView._PreBattleQueueView__onExitBattleButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.PreBattleQueueView._PreBattleQueueView__onMoveSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (moveTypeArgs=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.PreBattleQueueView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.PreBattleQueueView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.PreBattleQueueView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.PreBattleQueueView._loadModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.PreBattleQueueView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.PreBattleQueueView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.PreBattleQueueView.onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.PreBattleQueueView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.states.PreBattleQueueView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.states.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.states.SFViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.SFViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.SFViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.SFViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.SFViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.StateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.StatsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE", 
    "_onEntered", 
    "_onExited"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.StatsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.StatsState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.StatsState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.StatsState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.StatsState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.StatsState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.SubScopeSubLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.TopScopeTopLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.TopScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.TopScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.TopScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.TopScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.TopScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.TopScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "LAST_STAND_BATTLE_PAGE", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.VIEW_ALIAS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.VIEW_ALIAS"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.VehSkillTreeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.VehSkillTreeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.VehSkillTreeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.VehSkillTreeState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.VehSkillTreeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.VehSkillTreeState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.VehSkillTreeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### last_stand.gui.impl.lobby.states.VehiclePostProgressionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.states.VehiclePostProgressionState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.VehiclePostProgressionState"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.states.VehiclePostProgressionState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.VehiclePostProgressionState"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.states.VehiclePostProgressionState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.VehiclePostProgressionState"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.states.VehiclePostProgressionState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.VehiclePostProgressionState"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.states.VehiclePostProgressionState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.VehiclePostProgressionState"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.states.VehiclePostProgressionState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.VehiclePostProgressionState"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.states.VehiclePostProgressionState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.VehiclePostProgressionState"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.states.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.ViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.ViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.ViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.ViewSoundExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ViewSoundExtension__commonSoundManagers", 
    "destroySoundManager", 
    "initSoundManager", 
    "soundManager", 
    "startSoundSpace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### last_stand.gui.impl.lobby.states.ViewSoundExtension.destroySoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Equipment and Consumables

### last_stand.gui.impl.lobby.states.ViewSoundExtension.initSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### last_stand.gui.impl.lobby.states.ViewSoundExtension.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.states.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### last_stand.gui.impl.lobby.states.ViewSoundExtension.startSoundSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### last_stand.gui.impl.lobby.states.WeakMethodProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states._

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState", 
    "gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states._._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states._"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states._ConsumablesLoadoutStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getNavigationDescription", 
    "isStateReachable"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states._ConsumablesLoadoutStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states._ConsumablesLoadoutStatePrototype"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states._ConsumablesLoadoutStatePrototype.isStateReachable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states._ConsumablesLoadoutStatePrototype"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states._LastStandConsumableLoadoutState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "STATE_ID", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states._LastStandConsumableLoadoutState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states._LastStandConsumableLoadoutState"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states._LastStandLoadoutConfirmStateProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states._LastStandLoadoutStateCls

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_onEntered", 
    "_onExited", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states._LastStandLoadoutStateCls._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states._LastStandLoadoutStateCls"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states._LastStandLoadoutStateCls._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states._LastStandLoadoutStateCls"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LoadoutConfirmStatePrototype__forwardEvent", 
    "_LoadoutConfirmStatePrototype__loadoutController", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "waitForResult"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype.waitForResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states._LoadoutStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_LoadoutStatePrototype__loadoutController", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states._LoadoutStatePrototype._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states._LoadoutStatePrototype"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states._LoadoutStatePrototype._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states._LoadoutStatePrototype"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states._LoadoutStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.states._LoadoutStatePrototype"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.generateBasicLoadoutStateClasses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.getSettings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.states.playEnterTankSetupView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.states.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.setSettings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.states.showIntroVideo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.showMetaIntroView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.states.showNarrationWindowView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (useQueue=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand.gui.impl.lobby.states._ - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states._ - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype (Runtime class __bases__)
- last_stand.gui.impl.lobby.states._ - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states._._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.BarracksState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.BarracksState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.BarracksState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.BarracksState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.BarracksState.getNavigationDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.BarracksState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.BarracksState.registerTransitions (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- last_stand.gui.impl.lobby.states - **IMPORTS** -> gui.impl.lobby.hangar.playlists_states (Runtime module namespace reference)
- last_stand.gui.impl.lobby.states.LastStandAllVehiclesState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LastStandAllVehiclesState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandAllVehiclesState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandAllVehiclesState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandAllVehiclesState.getNavigationDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandAllVehiclesState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandAllVehiclesState._onExited (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandAllVehiclesState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandAllVehiclesState._onEntered (Runtime class dictionary)
- last_stand.gui.impl.lobby.states._LastStandLoadoutConfirmStateProto - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LastStandRewardPathState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LastStandRewardPathState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandRewardPathState.getNavigationDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandRewardPathState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandRewardPathState.serializeParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandRewardPathState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandRewardPathState._getViewLoadCtx (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandRewardPathState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandRewardPathState.getBackNavigationDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandRewardPathState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandRewardPathState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandRewardPathState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandRewardPathState._onExited (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandRewardPathState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandRewardPathState._onEntered (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ArmorState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.ArmorState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ArmorState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ArmorState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ArmorState.getNavigationDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ArmorState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ArmorState._showVideo (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- last_stand.gui.impl.lobby.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.impl.lobby.states.ViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.ViewLobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ViewLobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ViewLobbyState._onEntered (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.VehSkillTreeState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.VehSkillTreeState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.VehSkillTreeState.registerStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.VehSkillTreeState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.VehSkillTreeState.registerTransitions (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.VehSkillTreeState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.VehSkillTreeState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.GuiImplViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- last_stand.gui.impl.lobby.states._LoadoutStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states._LoadoutStatePrototype - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states._LoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.states._LoadoutStatePrototype - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states._LoadoutStatePrototype._onExited (Runtime class dictionary)
- last_stand.gui.impl.lobby.states._LoadoutStatePrototype - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states._LoadoutStatePrototype._onEntered (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.VehiclePostProgressionState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.VehiclePostProgressionState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.VehiclePostProgressionState.getNavigationDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.VehiclePostProgressionState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.VehiclePostProgressionState.serializeParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.VehiclePostProgressionState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.VehiclePostProgressionState._getViewLoadCtx (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.VehiclePostProgressionState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.VehiclePostProgressionState.registerTransitions (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.VehiclePostProgressionState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.VehiclePostProgressionState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.VehiclePostProgressionState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.VehiclePostProgressionState._onExited (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.VehiclePostProgressionState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.VehiclePostProgressionState._onEntered (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandRootHangarState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LastStandRootHangarState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandRootHangarState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ViewSoundExtension - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.ViewSoundExtension - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ViewSoundExtension.destroySoundManager (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ViewSoundExtension - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ViewSoundExtension.initSoundManager (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ViewSoundExtension - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ViewSoundExtension.startSoundSpace (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ViewSoundExtension - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.states.ViewSoundExtension.soundManager (Runtime property descriptor)
- last_stand.gui.impl.lobby.states.LAST_STAND_HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.HangarState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.HangarState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.HangarState.registerStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.HangarState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.HangarState.registerTransitions (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.HangarState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.HangarState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.HijackTransition - **INHERITS** -> gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.HijackTransition - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.HijackTransition.execute (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.HijackTransition - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.HijackTransition.getPriority (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.StatsState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.StatsState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.StatsState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.StatsState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.StatsState._onExited (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.StatsState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.StatsState._onEntered (Runtime class dictionary)
- last_stand.gui.impl.lobby.states - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState.getNavigationDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState.serializeParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState._getViewLoadCtx (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState.prbEntity (Runtime property descriptor)
- last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState._onExited (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandPreBattleQueueState._onEntered (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.PostBattleResultsStateMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.ModulesState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.ModulesState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ModulesState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ModulesState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ModulesState.registerTransitions (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ModulesState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ModulesState._onEntered (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.BattleQueueContainerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.BattleQueueContainerState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.BattleQueueContainerState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.BattleQueueContainerState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.BattleQueueContainerState.registerTransitions (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.BattleQueueContainerState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.BattleQueueContainerState.registerStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.BattleQueueContainerState - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.states.BattleQueueContainerState.prbDispatcher (Runtime property descriptor)
- last_stand.gui.impl.lobby.states.BattleQueueContainerState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.BattleQueueContainerState._BattleQueueContainerState__preventTransitionCheck (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LastStandHangarState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LastStandHangarState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandHangarState.getNavigationDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandHangarState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandHangarState.serializeParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandHangarState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandHangarState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandHangarState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandHangarState.registerStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandHangarState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandHangarState._onExited (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandHangarState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandHangarState._onEntered (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.TopScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.TopScopeTopLayerState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.TopScopeTopLayerState.registerStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.TopScopeTopLayerState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.TopScopeTopLayerState.registerTransitions (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.TopScopeTopLayerState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.TopScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.AccountSettingsKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LastStandBattleResultsState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LastStandBattleResultsState - **INHERITS** -> gui.battle_results.service.PostBattleResultsStateMixin (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LastStandBattleResultsState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandBattleResultsState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandBattleResultsState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandBattleResultsState.registerTransitions (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandConsumableLoadoutState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LastStandConsumableLoadoutState - **INHERITS** -> last_stand.gui.impl.lobby.states._LastStandConsumableLoadoutState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LastStandConsumableLoadoutState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandConsumableLoadoutState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState.getNavigationDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState.serializeParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState._getViewLoadCtx (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState.registerTransitions (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState._onExited (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandVehiclePreviewState._onEntered (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.OverviewState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.OverviewState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.OverviewState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- last_stand.gui.impl.lobby.states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyState.getMachine (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyState.serializeParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyState.makeTransition (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyState.getViewKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyState.registerTransitions (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyState.registerStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyState.compareParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyState.goTo (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyState.goBack (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyState.addGuardTransition (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyState.parentOf (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyState._onEntered (Runtime class dictionary)
- last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent (Runtime class dictionary)
- last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype.getNavigationDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype.waitForResult (Runtime class dictionary)
- last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype._onExited (Runtime class dictionary)
- last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states._LoadoutConfirmStatePrototype._onEntered (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.VIEW_ALIAS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.VIEW_ALIAS - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.VIEW_ALIAS._const_type (Runtime class dictionary)
- last_stand.gui.impl.lobby.states._LastStandLoadoutStateCls - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype (Runtime class __bases__)
- last_stand.gui.impl.lobby.states._LastStandLoadoutStateCls - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states._LastStandLoadoutStateCls._onExited (Runtime class dictionary)
- last_stand.gui.impl.lobby.states._LastStandLoadoutStateCls - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states._LastStandLoadoutStateCls._onEntered (Runtime class dictionary)
- last_stand.gui.impl.lobby.states._LastStandConsumableLoadoutState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype (Runtime class __bases__)
- last_stand.gui.impl.lobby.states._LastStandConsumableLoadoutState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states._LastStandConsumableLoadoutState.getNavigationDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.states - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- last_stand.gui.impl.lobby.states.PreBattleQueueView - **INHERITS** -> last_stand.gui.impl.lobby.base_view.BaseView (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.PreBattleQueueView._PreBattleQueueView__fillCommonInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.PreBattleQueueView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.PreBattleQueueView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.states.PreBattleQueueView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.states.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.PreBattleQueueView._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.PreBattleQueueView._PreBattleQueueView__onEscape (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.PreBattleQueueView._PreBattleQueueView__getSelectedDifficultyLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.PreBattleQueueView._PreBattleQueueView__fillSelectedDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.PreBattleQueueView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.PreBattleQueueView._PreBattleQueueView__onMoveSpace (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.PreBattleQueueView._loadModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.PreBattleQueueView._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.PreBattleQueueView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.PreBattleQueueView._PreBattleQueueView__onDifficultyLevelChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.PreBattleQueueView._PreBattleQueueView__fillSelectedVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.PreBattleQueueView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.states.PreBattleQueueView._PreBattleQueueView__app (Runtime property descriptor)
- last_stand.gui.impl.lobby.states.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.PreBattleQueueView.onUnitFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.PreBattleQueueView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.PreBattleQueueView._PreBattleQueueView__onExitBattleButtonClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState.getNavigationDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState.serializeParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState._getViewLoadCtx (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState.registerTransitions (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState._prepareExited (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState._onExited (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandHeroTankPreviewState._onEntered (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LootBoxMainState - **INHERITS** -> gui.impl.lobby.lootbox_system.states._LootBoxBaseState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LootBoxMainState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LootBoxMainState.getViewKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LootBoxMainState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LootBoxMainState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LootBoxMainState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LootBoxMainState.registerTransitions (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LootBoxMainState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LootBoxMainState._onEntered (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandLoadoutState - **INHERITS** -> last_stand.gui.impl.lobby.states._LastStandLoadoutStateCls (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LastStandLoadoutState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandLoadoutState.registerStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandLoadoutState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandLoadoutState.registerTransitions (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandLoadoutState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandLoadoutState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.SFViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.SFViewLobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.SFViewLobbyState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- last_stand.gui.impl.lobby.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.states.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.states.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.states._ConsumablesLoadoutStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states._ConsumablesLoadoutStatePrototype - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states._ConsumablesLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- last_stand.gui.impl.lobby.states._ConsumablesLoadoutStatePrototype - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states._ConsumablesLoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- last_stand.gui.impl.lobby.states - **IMPORTS** -> time (Runtime module namespace reference)
- last_stand.gui.impl.lobby.states.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.IAppLoader.changeSpace (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.IAppLoader.getWaitingWorker (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.IAppLoader.createBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.IAppLoader.switchAccountEntity (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.IAppLoader.attachCursor (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.IAppLoader.getAppStateID (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.IAppLoader.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.IAppLoader.createLobby (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.IAppLoader.detachCursor (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.IAppLoader.showLobby (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.IAppLoader.getSpaceID (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.IAppLoader.syncCursor (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.IAppLoader.destroyLobby (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.IAppLoader.getDefBattleApp (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.IAppLoader.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.IAppLoader.getApp (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.IAppLoader.handleKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.IAppLoader.destroyBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LastStandModeState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LastStandModeState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandModeState._registrationTransition (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandModeState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandModeState.registerStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandModeState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandModeState._isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandModeState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandModeState.registerTransitions (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandModeState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandModeState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState._getRestrictions (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState.serializeParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState.registerTransitions (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState._EditVehiclePlaylistsState__handleRestrictedEvent (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState.registerStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState._onExited (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState._EditVehiclePlaylistsState__handleSwitchEnableFeature (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState.getNavigationDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState._EditVehiclePlaylistsState__preventTransition (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState._PARENT_CLS (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LastStandEditPlaylistsState._onEntered (Runtime class dictionary)
- last_stand.gui.impl.lobby.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.states.LobbyStateDescription - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.states.LobbyStateDescription.Info (Runtime class dictionary)