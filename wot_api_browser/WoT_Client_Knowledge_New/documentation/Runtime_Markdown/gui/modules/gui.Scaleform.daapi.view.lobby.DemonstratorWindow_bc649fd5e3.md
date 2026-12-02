# gui.Scaleform.daapi.view.lobby.DemonstratorWindow

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.DemonstratorWindow
- **Objects:** 145
- **Updated:** 2026-12-02 11:01:01

## Objects

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/DemonstratorWindow.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "ArenaType", 
    "ArenasCache", 
    "BATTLE_TEMPLATES", 
    "BATTLE_TO_VEHICLE_LEVELS", 
    "BATTLE_TYPES", 
    "DemonstratorWindow", 
    "DemonstratorWindowMeta", 
    "GAME", 
    "GAMEPLAY", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISettingsCore", 
    "ListDAAPIDataProvider", 
    "MapListDataProvider", 
    "PrbAction", 
    "R", 
    "SPAWNS", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "division", 
    "g_currentVehicle", 
    "g_prbLoader", 
    "gameplay_ctx", 
    "int2roman", 
    "isDemonstratorExpert", 
    "itemgetter", 
    "lfilter", 
    "logging", 
    "old_div", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ArenasCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ArenasCache__getPointsList", 
    "cache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ArenasCache._ArenasCache__getPointsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ArenasCache"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ArenasCache.cache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ArenasCache"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BOT2", 
    "BOT3", 
    "MID3", 
    "TOP1", 
    "TOP2", 
    "TOP3", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_DemonstratorWindow__addListeners", 
    "_DemonstratorWindow__availableBattleTypes", 
    "_DemonstratorWindow__disableBattleButton", 
    "_DemonstratorWindow__enableBattleButton", 
    "_DemonstratorWindow__gameplaySelected", 
    "_DemonstratorWindow__getAvailableBattleLevelRange", 
    "_DemonstratorWindow__getAvailableLevelsBattleTypes", 
    "_DemonstratorWindow__isCommander", 
    "_DemonstratorWindow__isDemonstratorExpert", 
    "_DemonstratorWindow__isInUnit", 
    "_DemonstratorWindow__itemsCache", 
    "_DemonstratorWindow__levelSelected", 
    "_DemonstratorWindow__lobbyContext", 
    "_DemonstratorWindow__mapListDP", 
    "_DemonstratorWindow__mapSelected", 
    "_DemonstratorWindow__onServerSettingChanged", 
    "_DemonstratorWindow__onSettingsChanged", 
    "_DemonstratorWindow__onVehicleChanged", 
    "_DemonstratorWindow__packMMData", 
    "_DemonstratorWindow__removeListeners", 
    "_DemonstratorWindow__setGameplayTabs", 
    "_DemonstratorWindow__setLevelsList", 
    "_DemonstratorWindow__setMapsList", 
    "_DemonstratorWindow__setPlatoonWarning", 
    "_DemonstratorWindow__setSpawnsList", 
    "_DemonstratorWindow__settingsCore", 
    "_DemonstratorWindow__spawnSelected", 
    "_DemonstratorWindow__vehicleSelected", 
    "_dispose", 
    "_populate", 
    "onBattleStart", 
    "onGameplaySelected", 
    "onLvlSelected", 
    "onMapSelected", 
    "onPrbEntitySwitched", 
    "onSpawnSelected", 
    "onUnitPlayerRolesChanged", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.DemonstratorWindowMeta.DemonstratorWindowMeta", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__disableBattleButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__enableBattleButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__getAvailableBattleLevelRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__getAvailableLevelsBattleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__isCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__isInUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__packMMData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, levelType, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__setGameplayTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__setLevelsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__setMapsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__setPlatoonWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__setSpawnsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onBattleStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onGameplaySelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onLvlSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onMapSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onSpawnSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onUnitPlayerRolesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo, pPermissions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "as_enableBattleButtonS", 
    "as_enableExtendedSettingsS", 
    "as_enablePlatoonWarningS", 
    "as_getDPS", 
    "as_setGameplayTabsS", 
    "as_setLevelsS", 
    "as_setSpawnsS", 
    "onBattleStart", 
    "onGameplaySelected", 
    "onLvlSelected", 
    "onMapSelected", 
    "onSpawnSelected"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_enableBattleButtonS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_enableExtendedSettingsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_enablePlatoonWarningS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_getDPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_setGameplayTabsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabList, selectedTab)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_setLevelsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lvlList, selectedLvl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_setSpawnsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spawnList, selectedSpawn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.onBattleStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.onGameplaySelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.onLvlSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.onMapSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.onSpawnSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.GAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.GAMEPLAY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ASSAULT", 
    "ASSAULT1", 
    "ASSAULT2", 
    "CLAN", 
    "COMP7", 
    "CTF", 
    "CTF_30X30", 
    "DOMINATION", 
    "DOMINATION_30X30", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_TRAINING", 
    "ESCORT", 
    "EVENT", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FORTIFICATION", 
    "HISTORICAL", 
    "NATION", 
    "NEUTRAL", 
    "RANDOM", 
    "RANKED", 
    "RANKED_10X10", 
    "RESOURCE_POINT", 
    "SQUAD", 
    "TEAM", 
    "TEAM_7X7", 
    "TRAINING", 
    "platoon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener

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

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore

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

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "getSelectedIdxHandler", 
    "pyGetSelectedIdx", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "pySortOn", 
    "refreshRandomItems", 
    "refreshSingleItem", 
    "sortOnHandler", 
    "sortedCollection"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.getSelectedIdxHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.pyRequestItemAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.pyRequestItemRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startIndex, endIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.pySortOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fields, order)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.refreshRandomItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.refreshSingleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.sortOnHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldName, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.sortedCollection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_MapListDataProvider__lobbyContext", 
    "buildList", 
    "clear", 
    "collection", 
    "dispose", 
    "emptyItem", 
    "rebuildList"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.ListDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.rebuildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.PrbAction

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

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.R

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

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.SPAWNS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ANY", 
    "BLUE", 
    "RED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.g_currentVehicle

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

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.isDemonstratorExpert

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.itemgetter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

itemgetter(item, ...) --> itemgetter object

Return a callable object that fetches the given item(s) from its operand.
After f = itemgetter(2), the call f(r) returns r[2].
After g = itemgetter(2, 5, 3), the call g(r) returns (r[2], r[5], r[3])

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.lfilter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.old_div

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.refreshRandomItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.sortOnHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.refreshSingleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.GAMEPLAY - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **INHERITS** -> gui.Scaleform.daapi.view.meta.DemonstratorWindowMeta.DemonstratorWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onUnitPlayerRolesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onSpawnSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__isInUnit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__enableBattleButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__setMapsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onMapSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__packMMData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__isCommander (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__setLevelsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__getAvailableLevelsBattleTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onLvlSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__setGameplayTabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__disableBattleButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__setPlatoonWarning (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onGameplaySelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__setSpawnsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__getAvailableBattleLevelRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onBattleStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_enablePlatoonWarningS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.onLvlSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_getDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.onGameplaySelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.onSpawnSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.onMapSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_setLevelsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_setSpawnsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_enableExtendedSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_enableBattleButtonS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.onBattleStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_setGameplayTabsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.ListDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.rebuildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ArenasCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ArenasCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ArenasCache._ArenasCache__getPointsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ArenasCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ArenasCache.cache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.SPAWNS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.BATTLE_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow - **IMPORTS** -> account_helpers.gameplay_ctx (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.itemgetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)