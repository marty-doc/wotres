# frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list
- **Objects:** 44
- **Updated:** 2026-12-02 10:59:05

## Objects

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/epic_battles_list.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BATTLE_TYPES", 
    "ChannelCarouselEvent", 
    "EVENT_BUS_SCOPE", 
    "EpicBattlesList", 
    "EpicTrainingSettingsCtx", 
    "JoinEpicBattleTrainingCtx", 
    "MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES", 
    "POP_UP_CRITERIA", 
    "PREBATTLE_ALIASES", 
    "PREBATTLE_TYPE", 
    "R", 
    "SFViewLoadParams", 
    "SPECIAL_CLIENT_WINDOWS", 
    "TrainingsListBase", 
    "WindowLayer", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "channel_num_gen", 
    "events", 
    "g_eventBus", 
    "g_eventDispatcher"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.BATTLE_TYPES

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.ChannelCarouselEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CLOSE_ALL_EXCEPT_CURRENT", 
    "CLOSE_BUTTON_CLICK", 
    "MINIMIZE_ALL_CHANNELS", 
    "ON_WINDOW_CHANGE_FOCUS", 
    "ON_WINDOW_CHANGE_OPEN_STATE", 
    "OPEN_BUTTON_CLICK"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EVENT_BUS_SCOPE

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EpicBattlesList__updateWindowOpenState", 
    "_dispose", 
    "_getViewData", 
    "_populate", 
    "createTrainingRequest", 
    "joinTrainingRequest"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList._EpicBattlesList__updateWindowOpenState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList._getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList.createTrainingRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList.joinTrainingRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_EpicTrainingSettingsCtx__arenaTypeID", 
    "_EpicTrainingSettingsCtx__roundLen", 
    "areSettingsChanged", 
    "fetch", 
    "getArenaTypeID", 
    "getRoundLen", 
    "isArenaTypeIDChanged", 
    "isRoundLenChanged", 
    "setArenaTypeID", 
    "setRoundLen"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.areSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.fetch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.getArenaTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx"
}

**Additional Topics:** Battle Logic

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.getRoundLen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.isArenaTypeIDChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx"
}

**Additional Topics:** Battle Logic

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.isRoundLenChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.setArenaTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx"
}

**Additional Topics:** Battle Logic

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.setRoundLen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roundLen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.JoinEpicBattleTrainingCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CHANNEL_CAROUSEL_ITEM_TYPE_MESSENGER", 
    "CHANNEL_CAROUSEL_ITEM_TYPE_PREBATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.POP_UP_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.PREBATTLE_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.R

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.SFViewLoadParams"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.SPECIAL_CLIENT_WINDOWS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "EPIC_TRAINING_LIST", 
    "EPIC_TRAINING_ROOM", 
    "TRAINING_LIST", 
    "TRAINING_ROOM"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_TrainingsListBase__doLeave", 
    "_TrainingsListBase__setViewData", 
    "_createTrainingRoom", 
    "_dispose", 
    "_getViewData", 
    "_lobbyContext", 
    "_populate", 
    "onEscape", 
    "onLeave", 
    "onLegacyListReceived", 
    "onWindowMinimize", 
    "sendData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.TrainingFormMeta.TrainingFormMeta", 
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._TrainingsListBase__doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._TrainingsListBase__setViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._createTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase.onEscape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase.onLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase.onLegacyListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase.onWindowMinimize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase.sendData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listData, playersTotal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.WindowLayer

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

## Relationships

- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase - **INHERITS** -> gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase - **INHERITS** -> gui.Scaleform.daapi.view.meta.TrainingFormMeta.TrainingFormMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase.onLeave (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase.onEscape (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase.sendData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase.onLegacyListReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._TrainingsListBase__doLeave (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._getViewData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._createTrainingRoom (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase._TrainingsListBase__setViewData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.TrainingsListBase.onWindowMinimize (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.areSettingsChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.isArenaTypeIDChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.setArenaTypeID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.isRoundLenChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.getRoundLen (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.getArenaTypeID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.fetch (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicTrainingSettingsCtx.setRoundLen (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list - **IMPORTS** -> messenger.ext.channel_num_gen (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList - **INHERITS** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList.createTrainingRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList.joinTrainingRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList._EpicBattlesList__updateWindowOpenState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EpicBattlesList._getViewData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.SPECIAL_CLIENT_WINDOWS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.ChannelCarouselEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.BATTLE_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.SFViewLoadParams - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.SFViewLoadParams.uiImpl (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.JoinEpicBattleTrainingCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list.PREBATTLE_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)