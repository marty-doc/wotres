# gui.prb_control.entities.stronghold.unit.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.prb_control.entities.stronghold.unit.entity
- **Objects:** 350
- **Updated:** 2026-12-02 11:15:34

## Objects

### gui.prb_control.entities.stronghold.unit.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/stronghold/unit/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "BaseExternalUnitWaitingManager", 
    "BigWorld", 
    "DEFAULT_OK_WEB_REQUEST_ID", 
    "DynamicRosterSettings", 
    "ERROR_MAX_RETRY_COUNT", 
    "FORTIFICATIONS", 
    "FUNCTIONAL_FLAG", 
    "FrozenVehiclesConstants", 
    "FrozenVehiclesRequester", 
    "IGameSessionController", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "NotificationPriorityLevel", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "R", 
    "Response", 
    "ResponseCodes", 
    "SM_TYPE", 
    "SUCCESS_STATUSES", 
    "SelectResult", 
    "SlotVehicleFiltersUpdateCtx", 
    "StrongholdActionsHandler", 
    "StrongholdActionsValidator", 
    "StrongholdBrowserEntity", 
    "StrongholdBrowserEntryPoint", 
    "StrongholdBrowserPermissions", 
    "StrongholdConfirmDialogMeta", 
    "StrongholdDynamicRosterSettings", 
    "StrongholdEntity", 
    "StrongholdEntryPoint", 
    "StrongholdEventGetFrozenVehiclesCtx", 
    "StrongholdEventUnfreezeVehicleCtx", 
    "StrongholdJoinBattleCtx", 
    "StrongholdLeaveModeCtx", 
    "StrongholdMatchmakingInfoCtx", 
    "StrongholdPermissions", 
    "StrongholdSettings", 
    "StrongholdUnitRequestProcessor", 
    "StrongholdUnitStats", 
    "StrongholdUpdateCtx", 
    "StrongholdVehiclesWatcher", 
    "SystemMessages", 
    "TOOLTIPS", 
    "UNIT_ERROR", 
    "UNIT_RESTRICTION", 
    "UNIT_ROLE", 
    "UnfreezeVehicleDialogMeta", 
    "UnitBrowserEntity", 
    "UnitBrowserEntryPoint", 
    "UnitEntity", 
    "UnitEntryPoint", 
    "ValidationResult", 
    "_CREATION_TIMEOUT", 
    "account_helpers", 
    "backport", 
    "datetime", 
    "dependency", 
    "findFirst", 
    "g_clanCache", 
    "g_eventDispatcher", 
    "getStrongholdEventBattleModeSettings", 
    "getStrongholdEventEnabled", 
    "isLeaguesEnabled", 
    "isStrongholdsEnabled", 
    "messages", 
    "partial", 
    "prb_getters", 
    "prequeue_storage_getter", 
    "settings", 
    "time", 
    "time_utils", 
    "unit_items"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_BaseExternalUnitWaitingManager__processResponse", 
    "onResponseError", 
    "onResponseWebReqID", 
    "processRequest", 
    "stopRequest"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager._BaseExternalUnitWaitingManager__processResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager.onResponseError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager.onResponseWebReqID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webReqID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager.processRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager.stopRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.DEFAULT_OK_WEB_REQUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.DynamicRosterSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_extractSettings"
  ], 
  "bases": [
    "gui.prb_control.items.unit_items.UnitRosterSettings"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.DynamicRosterSettings._extractSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.DynamicRosterSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.ERROR_MAX_RETRY_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.FORTIFICATIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 134, 
  "attribute_names": [
    "BATTLEQUEUE_CLANPOSITION", 
    "BATTLEQUEUE_POSITION", 
    "BATTLEQUEUE_SEARCHENEMY", 
    "BATTLEQUEUE_WAITBATTLE", 
    "BATTLEQUEUE_YOURTEAM", 
    "CLANLISTWINDOW_TABLE_MEMBERNAME", 
    "CLANLISTWINDOW_TABLE_MONTHMINING", 
    "CLANLISTWINDOW_TABLE_ROLE", 
    "CLANLISTWINDOW_TABLE_WEEKMINING", 
    "DISCONNECTED_WARNING", 
    "DISCONNECTED_WARNINGDESCRIPTIONCENTERUNAVAILABLE", 
    "DISCONNECTED_WARNINGDESCRIPTIONROAMING", 
    "FORTBATTLEROOM_LISTHEADER_CLANPLAYERS", 
    "FORTBATTLEROOM_LISTHEADER_LEGIONARIESPLAYERS", 
    "FORTVEHPOPOVER_BTNSAVE", 
    "INSPIRE_INSPIRED", 
    "INSPIRE_INSPIRING", 
    "MAINWINDOW_MAINTENANCE_BODY", 
    "MAINWINDOW_MAINTENANCE_BUTTON", 
    "MAINWINDOW_MAINTENANCE_HEADER", 
    "ORDERS_ADDITIONAL_BRIEFING_2_0", 
    "ORDERS_COMBAT_PAYMENTS_2_0", 
    "ORDERS_MILITARY_EXERCISES_2_0", 
    "ORDERS_TACTICAL_TRAINING_2_0", 
    "RESERVES_TOOLTIP_ADDITIONALAPPLYEFFECT", 
    "RESERVES_TOOLTIP_APPLYDESCRIPTION_ARTILLERYSUPPORT", 
    "RESERVES_TOOLTIP_APPLYDESCRIPTION_INSPIRE", 
    "RESERVES_TOOLTIP_DISABLEDINBATTLE", 
    "RESERVES_TOOLTIP_DISABLEDREQUISITION", 
    "RESERVES_TOOLTIP_EMPTY", 
    "RESERVES_TOOLTIP_INSTORAGE", 
    "RESERVES_TOOLTIP_LEVEL", 
    "RESERVES_TOOLTIP_MAINAPPLYEFFECT", 
    "RESERVES_TOOLTIP_READYTOSELECT", 
    "RESERVES_TOOLTIP_SELECTED", 
    "RESERVES_TOOLTIP_WITHOUTPERMISSION", 
    "RESERVES_TOOLTIP_WITHPERMISSION", 
    "ROSTERINTROWINDOW_INTROVIEW_FORTBATTLES_NEXTTIMEOFBATTLESOON", 
    "ROSTERINTROWINDOW_INTROVIEW_FORTBATTLES_UNAVAILABLE", 
    "ROSTER_CLANMEMBERSNOTENOUGH", 
    "SORTIE_INTROVIEW_FORTBATTLES_AVAILABLE", 
    "SORTIE_INTROVIEW_FORTBATTLES_ENDOFBATTLESOON", 
    "SORTIE_INTROVIEW_FORTBATTLES_NEXTTIMEOFBATTLE", 
    "SORTIE_INTROVIEW_FORTBATTLES_NEXTTIMEOFBATTLESOON", 
    "SORTIE_INTROVIEW_FORTBATTLES_NEXTTIMEOFBATTLETODAY", 
    "SORTIE_INTROVIEW_FORTBATTLES_NEXTTIMEOFBATTLETOMORROW", 
    "SORTIE_INTROVIEW_FORTBATTLES_UNAVAILABLE", 
    "SORTIE_INTROVIEW_TITLE", 
    "SORTIE_LISTVIEW_ENTERBTN", 
    "SORTIE_LISTVIEW_ENTERTEXT", 
    "SORTIE_LISTVIEW_NOTSELECTED", 
    "SORTIE_LISTVIEW_TEAMMEMBERS", 
    "SORTIE_LISTVIEW_TEAMVEHICLESSTUB", 
    "SORTIE_MEMBER_SLOT_FOR_LEGIONARY", 
    "SORTIE_MEMBER_SLOT_FOR_LEGIONARY_SEARCH", 
    "SORTIE_ROOM_CANDIDATES", 
    "SORTIE_ROOM_CHAT", 
    "SORTIE_ROOM_DESCRIPTION", 
    "SORTIE_ROOM_FIGHT", 
    "SORTIE_ROOM_INVITEFRIENDS", 
    "SORTIE_ROOM_LEAVEBTN", 
    "SORTIE_ROOM_LEVEL", 
    "SORTIE_ROOM_MEMBERS", 
    "SORTIE_ROOM_NOTREADY", 
    "SORTIE_ROOM_READY", 
    "SORTIE_ROOM_TITLE", 
    "SORTIE_SLOT_EMPTYSLOT", 
    "SORTIE_SLOT_TAKEPLACE", 
    "SORTIE_VEHICLESELECTOR_DESCRIPTION", 
    "STRONGHOLDBUILDS_DIRECTION", 
    "STRONGHOLDBUILDS_DIRECTIONENEMY", 
    "STRONGHOLDBUILDS_DIRECTION_A", 
    "STRONGHOLDBUILDS_DIRECTION_B", 
    "STRONGHOLDBUILDS_DIRECTION_C", 
    "STRONGHOLDBUILDS_DIRECTION_D", 
    "STRONGHOLDBUILDS_MAPNAME", 
    "STRONGHOLDBUILDS_MAPUNKNOWN", 
    "STRONGHOLDBUILDS_POINT1", 
    "STRONGHOLDBUILDS_POINT2", 
    "STRONGHOLDBUILDS_POINT3", 
    "STRONGHOLDBUILDS_POINT4", 
    "STRONGHOLDBUILDS_POINT5", 
    "STRONGHOLDBUILDS_POINT6", 
    "STRONGHOLDBUILDS_REWARDFIRSTTIME", 
    "STRONGHOLDBUILDS_REWARDPOINT1", 
    "STRONGHOLDBUILDS_REWARDPOINT2", 
    "STRONGHOLDBUILDS_REWARDPOINT3", 
    "STRONGHOLDBUILDS_REWARDPOINT4", 
    "STRONGHOLDBUILDS_REWARDPOINT5", 
    "STRONGHOLDBUILDS_REWARDPOINT6", 
    "STRONGHOLDBUILDS_REWARDREQUISITION", 
    "STRONGHOLDBUILDS_TOTALDESCRIPTION", 
    "STRONGHOLDBUTTONS_MAKEINVISIBLE", 
    "STRONGHOLDBUTTONS_MAKEINVISIBLESTATUS", 
    "STRONGHOLDBUTTONS_MAKEVISIBLE", 
    "STRONGHOLDBUTTONS_MAKEVISIBLESTATUS", 
    "STRONGHOLDDIRECTION_A", 
    "STRONGHOLDDIRECTION_B", 
    "STRONGHOLDDIRECTION_C", 
    "STRONGHOLDDIRECTION_D", 
    "STRONGHOLDDIRECTION_ENUM", 
    "STRONGHOLDINFO_SORTIE", 
    "STRONGHOLDINFO_STRONGHOLD", 
    "STRONGHOLDMAP_RANDOMMAP", 
    "STRONGHOLDPOPOVER_COMMANDERHEADER", 
    "STRONGHOLDPOPOVER_HEADER", 
    "STRONGHOLDRESERVE_BOOST", 
    "STRONGHOLDRESERVE_HEAVYTRUCKS", 
    "STRONGHOLDRESERVE_REQUISITION", 
    "STRONGHOLDRESERVE_SUPPORT", 
    "STRONGHOLDRESERVE_TOOLTIP_CONDITION", 
    "STRONGHOLDRESERVE_TOOLTIP_CONDITIONREQUISITION", 
    "STRONGHOLDRESERVE_TOOLTIP_HEAVYTRUCKSACTIVATION", 
    "STRONGHOLDRESERVE_TOOLTIP_REQUISITIONACTIVATION", 
    "STRONGHOLDRESERVE_TOOLTIP_SUPPORTACTIVATION", 
    "STRONGHOLDSLOT_SELECTEDVEHICLESCOUNT", 
    "STRONGHOLDTABLE_RATING", 
    "STRONGHOLDTABLE_ROSTER", 
    "STRONGHOLDTABLE_TECH", 
    "STRONGHOLDTITLE_SORTIE", 
    "STRONGHOLDTITLE_STRONGHOLD", 
    "STRONGHOLDTOOLTIPS_CROSSSWORDS", 
    "STRONGHOLDTOOLTIPS_FORTTITLE", 
    "STRONGHOLDTOOLTIPS_HOURS", 
    "STRONGHOLDTOOLTIPS_MINUTS", 
    "STRONGHOLDTOOLTIPS_SORTIETITLE", 
    "STRONGHOLD_TEAMHEADER", 
    "TOOLTIP_VEHICLETYPES_BODY", 
    "UNIT_WINDOW_WILLSEARCHPLAYERS", 
    "getDirection"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.FORTIFICATIONS.getDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.FORTIFICATIONS"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.FUNCTIONAL_FLAG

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL_VEHICLES_FROZEN", 
    "E_SPARE_PARTS_CHANGED", 
    "E_VEHICLE_FREEZE", 
    "E_VEHICLE_FREEZE_ALL", 
    "E_VEHICLE_UNFREEZE", 
    "E_VEHICLE_UNFREEZE_ALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_FrozenVehiclesRequester__RCService", 
    "_FrozenVehiclesRequester__cache", 
    "_FrozenVehiclesRequester__clearSubscription", 
    "_FrozenVehiclesRequester__defaultCache", 
    "_FrozenVehiclesRequester__eventsManager", 
    "_FrozenVehiclesRequester__getChannelName", 
    "_FrozenVehiclesRequester__isStarted", 
    "_FrozenVehiclesRequester__onClosed", 
    "_FrozenVehiclesRequester__subscribe", 
    "_FrozenVehiclesRequester__subscription", 
    "_onMessage", 
    "canStart", 
    "getCache", 
    "getFrozenVehicles", 
    "getSparePartsBalance", 
    "getUnfreezePrice", 
    "isCacheEmpty", 
    "isStarted", 
    "onUpdated", 
    "removeFromFrozenVehicle", 
    "setInitialDataAndStart", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester._FrozenVehiclesRequester__clearSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester._FrozenVehiclesRequester__defaultCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester._FrozenVehiclesRequester__getChannelName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester._FrozenVehiclesRequester__onClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester._FrozenVehiclesRequester__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester._onMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.canStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.getFrozenVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.getSparePartsBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.getUnfreezePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.isCacheEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.removeFromFrozenVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerSpaID, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.setInitialDataAndStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.IGameSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.IGameSessionController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.IGameSessionController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.IGameSessionController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.IGameSessionController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.IGameSessionController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.IGameSessionController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.IGameSessionController"
}

**Additional Topics:** Entities and Components, Statistics and Analytics, Battle Logic, BigWorld Engine

### gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.IGameSessionController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.IGameSessionController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.IGameSessionController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.IGameSessionController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.IGameSessionController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.IGameSessionController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.IGameSessionController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.IGameSessionController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.IGameSessionController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.IGameSessionController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.IGameSessionController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.NotificationPriorityLevel"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.PREBATTLE_TYPE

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

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.R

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

**Additional Topics:** XML and Game Configuration, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.Response

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getCode", 
    "getData", 
    "getExtraCode", 
    "getHeaders", 
    "getTxtString", 
    "isSuccess"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract._Response"
  ]
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.Response.getCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.Response"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.Response.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.Response"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.Response.getExtraCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.Response"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.Response.getHeaders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.Response"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.Response.getTxtString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.Response"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.Response.isSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.Response"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.ResponseCodes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACCOUNT_ALREADY_APPLIED", 
    "ACCOUNT_ALREADY_INVITED", 
    "ACCOUNT_ALREADY_IN_CLAN", 
    "ACCOUNT_BANNED", 
    "ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "ACCOUNT_IN_COOLDOWN", 
    "ACCOUNT_IN_TRANSACTION", 
    "ACCOUNT_NOT_IN_CLAN", 
    "APPLICATION_DOES_NOT_EXIST", 
    "APPLICATION_IS_NOT_ACTIVE", 
    "AUTHENTIFICATION_ERROR", 
    "BAD_REQUEST", 
    "CLAN_ALREADY_DISBANDED", 
    "CLAN_DOES_NOT_EXIST", 
    "CLAN_IN_TRANSACTION", 
    "CLAN_IS_DISBANDED", 
    "CLAN_IS_FULL", 
    "CLAN_IS_NOT_ACTIVE", 
    "EXPORTER_DISABLED", 
    "EXPORTER_ERROR", 
    "GLOBAL_MAP_DISABLED", 
    "GLOBAL_MAP_ERROR", 
    "INVITE_DOES_NOT_EXIST", 
    "INVITE_IS_NOT_ACTIVE", 
    "NO_ERRORS", 
    "PERMISSION_DENIED", 
    "RATINGS_NOT_FOUND", 
    "RECRUITING_POLICY_MISMATCH", 
    "SPA_DISABLED", 
    "SPA_ERROR", 
    "STRONGHOLD_NOT_FOUND", 
    "TOO_MANY_APPLICATIONS", 
    "TOO_MANY_INVITES", 
    "UNKNOWN_ACCOUNT", 
    "UNKNOWN_ERROR", 
    "W2GT_ERROR", 
    "WGCCBE_DISABLED", 
    "WGCCBE_ERROR", 
    "WGCCFE_DISABLED", 
    "WGCCFE_ERROR", 
    "WGCG_ERROR", 
    "WGRS_DISABLED", 
    "WGRS_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.SelectResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SelectResult(isProcessed, newEntry)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.SlotVehicleFiltersUpdateCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "fromPrbCtx", 
    "getCooldown", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.SlotVehicleFiltersUpdateCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.SlotVehicleFiltersUpdateCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.SlotVehicleFiltersUpdateCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.SlotVehicleFiltersUpdateCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.SlotVehicleFiltersUpdateCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.SlotVehicleFiltersUpdateCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_canDoAutoSearch", 
    "_sendBattleQueueRequest", 
    "exitFromPlayersMatchingMode", 
    "exitFromQueue", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler._canDoAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler._sendBattleQueueRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler.exitFromPlayersMatchingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler.showGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createPlayerValidator", 
    "_createSlotsValidator", 
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsValidator._createPlayerValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsValidator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsValidator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsValidator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsValidator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_loadUnit", 
    "_unloadUnit", 
    "canKeepMode", 
    "fini", 
    "getPermissions", 
    "init", 
    "leave"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitBrowserEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity._loadUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity._unloadUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity.canKeepMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitBrowserEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserPermissions"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserPermissions"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdConfirmDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nDialogMeta"
  ]
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdDynamicRosterSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_extractSettings", 
    "getMinClanMembersCount"
  ], 
  "bases": [
    "gui.prb_control.items.unit_items.DynamicRosterSettings"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdDynamicRosterSettings._extractSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit, strongholdData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdDynamicRosterSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdDynamicRosterSettings.getMinClanMembersCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdDynamicRosterSettings"
}

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 109, 
  "attribute_names": [
    "MATCHMAKING_BATTLE_BUTTON_BATTLE", 
    "MATCHMAKING_BATTLE_BUTTON_SORTIE", 
    "MATCHMAKING_ZERO_TIME_WAITING_FOR_DATA", 
    "SH_REQUEST_COOLDOWN", 
    "_StrongholdEntity__calculatePeripheryTimeHelper", 
    "_StrongholdEntity__cancelMatchmakingTimer", 
    "_StrongholdEntity__checkBattleMode", 
    "_StrongholdEntity__checkStrongholdEvent", 
    "_StrongholdEntity__doClockworkLogic", 
    "_StrongholdEntity__frozenVehiclesReceived", 
    "_StrongholdEntity__frozenVehiclesUpdated", 
    "_StrongholdEntity__gameSession", 
    "_StrongholdEntity__getEventFrozenVehicles", 
    "_StrongholdEntity__isAnyPlayerEquipmentCommander", 
    "_StrongholdEntity__isEquipmentRoleChanged", 
    "_StrongholdEntity__isMatchmakingTimerLoopExist", 
    "_StrongholdEntity__isStrongholdEventEnabled", 
    "_StrongholdEntity__onCommanderChanged", 
    "_StrongholdEntity__onExternalLegionariesMatchingToggle", 
    "_StrongholdEntity__onParentControlNotify", 
    "_StrongholdEntity__onReadyButtonEnabled", 
    "_StrongholdEntity__onStrongholdUpdate", 
    "_StrongholdEntity__onUnfreezeVehicleDialogCallback", 
    "_StrongholdEntity__onUpdateHeader", 
    "_StrongholdEntity__onUpdateReserve", 
    "_StrongholdEntity__onUpdateState", 
    "_StrongholdEntity__onUpdateTimer", 
    "_StrongholdEntity__processResponseMessage", 
    "_StrongholdEntity__unfreezeVehicleRequestCallback", 
    "_StrongholdEntity__updateRosterSettings", 
    "_buildPermissions", 
    "_buildPlayerInfo", 
    "_buildStats", 
    "_convertUTCStructToLocalTimestamp", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createRosterSettings", 
    "_getClanMembers", 
    "_getCurrentUTCTime", 
    "_getRequestHandlers", 
    "_getRequestProcessor", 
    "_getUnitRevision", 
    "_hasInArenaMembers", 
    "_isInQueue", 
    "_isPlayerInSlot", 
    "_onPlayersMatchingDataUpdated", 
    "_showUnitActionNames", 
    "_updateMatchmakingTimer", 
    "animationNotAvailable", 
    "assign", 
    "canKeepMode", 
    "canPlayerDoAction", 
    "canShowMaintenance", 
    "canShowStrongholdsBattleQueue", 
    "changeOpened", 
    "doBattleQueue", 
    "doSelectAction", 
    "exitFromPlayersMatchingMode", 
    "fini", 
    "forceTimerEvent", 
    "getCandidates", 
    "getConfirmDialogMeta", 
    "getEventFrozenVehicles", 
    "getIsStrongholdEventEnabled", 
    "getMatchmakingInfo", 
    "getQueueType", 
    "getRosterSettings", 
    "getSecondsCountInPlayersMatching", 
    "getSlotFilters", 
    "getSlotsInPlayersMatching", 
    "getStrongholdSettings", 
    "hasEventFrozenVehicles", 
    "hasLockedState", 
    "inPlayersMatchingMode", 
    "init", 
    "initEvents", 
    "isFirstBattle", 
    "isPlayerJoined", 
    "isPlayersMatchingAvailable", 
    "isSortie", 
    "isStrongholdSettingsValid", 
    "isStrongholdUnitFreezed", 
    "isStrongholdUnitWaitingForData", 
    "leave", 
    "onUnfreezeVehicleInSlot", 
    "onUnitErrorReceived", 
    "onUnitNotifyReceived", 
    "onUnitResponseReceived", 
    "rejoin", 
    "request", 
    "requestMaintenanceUpdate", 
    "requestSlotVehicleFilters", 
    "requestUpdateStronghold", 
    "setEquipmentCommander", 
    "setReserve", 
    "setVehicleTypeFilter", 
    "setVehiclesFilter", 
    "stopPlayersMatching", 
    "strongholdDataChanged", 
    "unit_onUnitExtraChanged", 
    "unit_onUnitFlagsChanged", 
    "unit_onUnitMembersListChanged", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unsetReserve", 
    "updateStrongholdData"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__calculatePeripheryTimeHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseTimeUTC)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__cancelMatchmakingTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__checkBattleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header, isFirstBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, BigWorld Engine, Entities and Components

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__frozenVehiclesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updatedSpaIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__getEventFrozenVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__isAnyPlayerEquipmentCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** Equipment and Consumables, BigWorld Engine, Crew and Skills, Entities and Components

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__isEquipmentRoleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (left, right)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** Equipment and Consumables, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__isMatchmakingTimerLoopExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__isStrongholdEventEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__onExternalLegionariesMatchingToggle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inExternalLegionariesMatching)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__onUpdateHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__unfreezeVehicleRequestCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, response, playerSpaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** Client-Server Communication, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._convertUTCStructToLocalTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._getCurrentUTCTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._getRequestHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._getUnitRevision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._hasInArenaMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.changeOpened

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.doBattleQueue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.exitFromPlayersMatchingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.getIsStrongholdEventEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.getSecondsCountInPlayersMatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.getStrongholdSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.isFirstBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.isStrongholdSettingsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.isStrongholdUnitFreezed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.onUnfreezeVehicleInSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.onUnitErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, unitMgrID, errorCode, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.rejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.requestMaintenanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.requestSlotVehicleFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.setReserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.setVehicleTypeFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.setVehiclesFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.unit_onUnitExtraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.unit_onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_StrongholdEntryPoint__cancelProcessingTimeout", 
    "_StrongholdEntryPoint__clear", 
    "_StrongholdEntryPoint__ctxProcessingTimeout", 
    "_StrongholdEntryPoint__startProcessingCtx", 
    "create", 
    "join", 
    "onUnitJoined"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint._StrongholdEntryPoint__cancelProcessingTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint._StrongholdEntryPoint__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint._StrongholdEntryPoint__ctxProcessingTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint._StrongholdEntryPoint__startProcessingCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint.onUnitJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgrID, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEventGetFrozenVehiclesCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEventGetFrozenVehiclesCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEventGetFrozenVehiclesCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEventGetFrozenVehiclesCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEventGetFrozenVehiclesCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEventUnfreezeVehicleCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getRequestArgs", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEventUnfreezeVehicleCtx.getRequestArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEventUnfreezeVehicleCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEventUnfreezeVehicleCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEventUnfreezeVehicleCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdEventUnfreezeVehicleCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdEventUnfreezeVehicleCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.entity.StrongholdJoinBattleCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "fromPrbCtx", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdJoinBattleCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdJoinBattleCtx"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdJoinBattleCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdJoinBattleCtx"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### gui.prb_control.entities.stronghold.unit.entity.StrongholdLeaveModeCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "fromPrbCtx", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdLeaveModeCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdLeaveModeCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdLeaveModeCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdLeaveModeCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### gui.prb_control.entities.stronghold.unit.entity.StrongholdMatchmakingInfoCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "fromPrbCtx", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdMatchmakingInfoCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdMatchmakingInfoCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdMatchmakingInfoCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdMatchmakingInfoCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_StrongholdSettings__makeDiff", 
    "_StrongholdSettings__setData", 
    "_StrongholdSettings__setHeader", 
    "_StrongholdSettings__setReadyButtonEnabled", 
    "_StrongholdSettings__setReserve", 
    "_StrongholdSettings__setState", 
    "_StrongholdSettings__setTimer", 
    "_StrongholdSettings__strongholdDataProxy", 
    "_StrongholdSettings__validateData", 
    "clearSelectedReserves", 
    "fini", 
    "forceCleanData", 
    "getData", 
    "getHeader", 
    "getReserve", 
    "getReserveOrder", 
    "getSlotsInPlayersMatching", 
    "getState", 
    "getTimer", 
    "init", 
    "isFirstBattle", 
    "isPlayersMatchingAvailable", 
    "isSortie", 
    "isStrongholdUnitFreezed", 
    "isValid", 
    "updateData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings._StrongholdSettings__makeDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newRawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings._StrongholdSettings__setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newRawData, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings._StrongholdSettings__setHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings._StrongholdSettings__setReadyButtonEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings._StrongholdSettings__setReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings._StrongholdSettings__setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings._StrongholdSettings__setTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings._StrongholdSettings__strongholdDataProxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings._StrongholdSettings__validateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.clearSelectedReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.forceCleanData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.getReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.getReserveOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.getSlotsInPlayersMatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.getTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.isFirstBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.isPlayersMatchingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.isSortie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.isStrongholdUnitFreezed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_sendNextRequest", 
    "_sendRequest", 
    "clansCtrl", 
    "doRawRequest", 
    "doRequest", 
    "doRequestChain", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.requester.IUnitRequestProcessor"
  ]
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor._sendNextRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, chain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor._sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor.doRawRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor.doRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor.doRequestChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, chain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

UnitStats(readyCount, occupiedSlotsCount, openedSlotsCount, freeSlotsCount, curTotalLevel, levelsSeq, clanMembersInRoster, legionariesInRoster, playersMatchingSlotsCount)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "clanMembersInRoster", 
    "curTotalLevel", 
    "freeSlotsCount", 
    "legionariesInRoster", 
    "levelsSeq", 
    "occupiedSlotsCount", 
    "openedSlotsCount", 
    "playersMatchingSlotsCount", 
    "readyCount"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new UnitStats object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new UnitStats object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats.clanMembersInRoster

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats"
}

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats.curTotalLevel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats.freeSlotsCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats.legionariesInRoster

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats.levelsSeq

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats.occupiedSlotsCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats.openedSlotsCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats.playersMatchingSlotsCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats.readyCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUpdateCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_StrongholdUpdateCtx__rev", 
    "fromPrbCtx", 
    "getCooldown", 
    "getRequestType", 
    "getRev"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUpdateCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUpdateCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUpdateCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUpdateCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUpdateCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUpdateCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.StrongholdUpdateCtx.getRev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.StrongholdUpdateCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.StrongholdVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UNIT_ERROR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 116, 
  "attribute_names": [
    "ACCOUNT_BANNED", 
    "ACCOUNT_RESTORED", 
    "ADD_MEMBER_FAIL", 
    "ADD_PLAYER_FAIL", 
    "ALREADY_INVITED", 
    "ALREADY_IN_SLOT", 
    "ALREADY_JOINED_UNIT", 
    "ASSIGN_MEMBER_FAIL", 
    "ASYNC_CALL_FAILED", 
    "BAD_ACCOUNT_TYPE", 
    "BAD_ARENA_BONUS_TYPE", 
    "BAD_CLAN", 
    "BAD_DIVISION", 
    "BAD_FALLOUT_TYPE", 
    "BAD_JOINING_ACC", 
    "BAD_PARAMS", 
    "BAD_POINTS_SUM", 
    "BAD_ROSTER_PACK", 
    "BAD_SLOT_IDX", 
    "BAD_VEHICLES_SET", 
    "BAD_VEHICLE_LEVEL", 
    "BAD_VEHICLE_TYPE", 
    "BAD_WGSH_CMD", 
    "CANNOT_LEAD", 
    "CANT_CHANGE_DIVISION", 
    "CANT_FIND_UNIT_MGR", 
    "CANT_INVITE", 
    "CANT_PICK_LEADER", 
    "CLAN_CHANGED", 
    "COMP7_QUALIFICATION", 
    "COOLDOWN", 
    "EXPIRED_PLAY_LIMITS", 
    "EXPIRED_PLAY_LIMITS_TO_COMMANDER", 
    "EXTERNAL_UNIT_NOT_ENABLED", 
    "FAIL_EXT_ACCOUNT_CALL", 
    "FAIL_EXT_BATTLE_MGR_CALL", 
    "FAIL_EXT_UNIT_MGR_CALL", 
    "FAIL_EXT_UNIT_QUEUE_CALL", 
    "FAIL_EXT_UNIT_QUEUE_START", 
    "FAIL_UNIT_METHOD", 
    "FORT_BATTLE_END", 
    "GET_READY_VEHICLE_FAIL", 
    "GET_VEHICLE_FAIL", 
    "HAS_IN_ARENA_MEMBERS", 
    "INSUFFICIENT_ROLE", 
    "INVALID_ACCOUNT", 
    "INVITE_REMOVED", 
    "JOIN_CTX_LOCK", 
    "KICKED_CANDIDATE", 
    "KICKED_PLAYER", 
    "KICKED_PLAYER_TO_JOIN_ASSEMBLED_UNIT", 
    "KICKED_SEARCH_ONLY_PLAYER", 
    "LEGIONARIES_FORBIDDEN", 
    "MODE_OFFLINE", 
    "NOT_IDLE", 
    "NOT_INVITED", 
    "NOT_IN_QUEUE", 
    "NOT_IN_SEARCH", 
    "NOT_READY", 
    "NO_ACCOUNT", 
    "NO_ARENA_VEHICLES", 
    "NO_AVAILABLE_SLOTS", 
    "NO_CLAN_MEMBERS", 
    "NO_PLAYER", 
    "NO_UNIT", 
    "NO_UNIT_ASSEMBLER", 
    "NO_UNIT_MGR", 
    "NO_VEHICLES", 
    "OFFLINE_PLAYER", 
    "OFF_SEASON", 
    "OK", 
    "PLAYER_IGNORED", 
    "PLAYER_READY", 
    "PREV_RATED_BATTLE_IN_PROGRESS", 
    "REMOVED_PLAYER", 
    "REMOVE_PLAYER_FAIL", 
    "RESTRICT_INVITED", 
    "RESTRICT_LEGIONARIES", 
    "SET_MEMBER_READY_FAIL", 
    "SLOT_NOT_CLOSED", 
    "SLOT_OCCUPIED", 
    "SLOT_RESERVED", 
    "SORTIES_FORBIDDEN", 
    "SPEC_BATTLE_END", 
    "TIMEOUT", 
    "TOO_FEW_POINTS", 
    "TOO_FEW_VEHICLES", 
    "TOO_FEW_VEHICLE_TYPE", 
    "TOO_MANY_CLOSED_SLOTS", 
    "TOO_MANY_LEGIONARIES", 
    "TOO_MANY_ROSTERS", 
    "TOO_MANY_VEHICLES", 
    "TOO_MANY_VEHICLE_TYPE", 
    "UNIT_ADD_FAIL", 
    "UNIT_ASSEMBLER_DISABLED", 
    "UNIT_ASSEMBLER_NO_DATE_RECEIVED", 
    "UNIT_ASSEMBLER_NO_MATCH_POSSIBLE", 
    "UNIT_ASSEMBLER_TIMEOUT", 
    "UNIT_ASSEMBLER_UNIT_NOT_SUPPORTED", 
    "UNIT_BACK_TO_QUEUE", 
    "UNIT_CHANGED_LEADER", 
    "UNIT_DESTROYED", 
    "UNIT_KICKED_FROM_QUEUE", 
    "UNIT_LOCKED_IN_QUEUE", 
    "UNIT_MGR_ENTITY_CREATION_FAIL", 
    "UNIT_NOT_IN_QUEUE", 
    "UNIT_RESTORED", 
    "VEHICLE_MISMATCH", 
    "VEHICLE_NOT_CHOSEN", 
    "WAITING_FOR_JOIN", 
    "WRONG_UNITMGR", 
    "WRONG_UNIT_API", 
    "WRONG_UNIT_REQUISITES", 
    "WRONG_VEHICLE"
  ], 
  "bases": []
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UNIT_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "BAN_IS_SET", 
    "COMMANDER_VEHICLE_NOT_SELECTED", 
    "CURFEW", 
    "FORT_DISABLED", 
    "HAS_FROZEN_VEHICLES", 
    "INVALID_TOTAL_LEVEL", 
    "IS_IN_ARENA", 
    "IS_IN_IDLE", 
    "IS_IN_PRE_ARENA", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MAX_TOTAL_LEVEL", 
    "MIN_SLOTS", 
    "MIN_TOTAL_LEVEL", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "NEED_PLAYERS_SEARCH", 
    "NOT_IN_SLOT", 
    "NOT_READY_IN_SLOTS", 
    "PLAY_LIMITS_IS_ACTIVE", 
    "RANK_RESTRICTION", 
    "ROTATION_GROUP_LOCKED", 
    "UNDEFINED", 
    "UNIT_INACTIVE_PERIPHERY_BATTLE", 
    "UNIT_INACTIVE_PERIPHERY_SORTIE", 
    "UNIT_INACTIVE_PERIPHERY_UNDEF", 
    "UNIT_IS_FULL", 
    "UNIT_IS_IN_PLAYERS_MATCHING", 
    "UNIT_IS_LOCKED", 
    "UNIT_MAINTENANCE", 
    "UNIT_MIN_CLAN_MEMBERS", 
    "UNIT_NOT_FULL", 
    "UNIT_WAITINGFORDATA", 
    "UNIT_WILL_SEARCH_PLAYERS", 
    "UNIT_WRONG_DATA", 
    "UNSUITABLE_VEHICLE", 
    "VEHICLES_GROUP_IS_FULL", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CREW_NOT_FULL", 
    "VEHICLE_INVALID_LEVEL", 
    "VEHICLE_IS_IN_BATTLE", 
    "VEHICLE_LIMITS", 
    "VEHICLE_NOT_SELECTED", 
    "VEHICLE_NOT_VALID", 
    "VEHICLE_NOT_VALID_FOR_EVENT", 
    "VEHICLE_RENT_IS_OVER", 
    "VEHICLE_WRONG_MODE", 
    "XP_PENALTY_VEHICLE_LEVELS", 
    "ZERO_TOTAL_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UNIT_ROLE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ADD_REMOVE_MEMBERS", 
    "AUTO_SEARCH", 
    "CAN_LEAD", 
    "CAN_USE_BOOST_EQUIPMENTS", 
    "CAN_USE_EXTRA_EQUIPMENTS", 
    "CHANGE_LEADERSHIP", 
    "CHANGE_ROSTER", 
    "COMMANDER_UPDATES", 
    "CREATOR", 
    "DEFAULT", 
    "INVITED", 
    "INVITE_KICK_PLAYERS", 
    "IN_ARENA", 
    "IN_AUTO_SEARCH", 
    "LEGIONARY", 
    "MANAGER", 
    "NON_IDLE", 
    "NO_LEGIONARY_CANDIDATES", 
    "OFFLINE", 
    "PRE_ARENA", 
    "SELF_ONLY", 
    "SELF_UNLOCKED", 
    "SOCIAL_ROLES", 
    "START_STOP_BATTLE"
  ], 
  "bases": []
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnfreezeVehicleDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getMessage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta"
  ]
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.UnfreezeVehicleDialogMeta.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnfreezeVehicleDialogMeta"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.UnitBrowserEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 100, 
  "attribute_names": [
    "_addClientUnitListeners", 
    "_assign", 
    "_buildPermissions", 
    "_clearVehicle", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createCooldownManager", 
    "_createRequestProcessor", 
    "_createRosterSettings", 
    "_createVehicelsWatcher", 
    "_doStartBattleRequest", 
    "_doStopBattleRequest", 
    "_getRequestHandlers", 
    "_getRequestProcessor", 
    "_getTimeLeftInIdle", 
    "_isInCoolDown", 
    "_reassign", 
    "_removeClientUnitListeners", 
    "_resetPlayerReadiness", 
    "_setReady", 
    "_setVehicle", 
    "_switchActionsValidator", 
    "_switchRosterSettings", 
    "_unassign", 
    "addListener", 
    "assign", 
    "changeComment", 
    "changeDivision", 
    "changeOpened", 
    "closeSlot", 
    "doAction", 
    "doAutoSearch", 
    "doBattleQueue", 
    "doLeadershipNotificationShown", 
    "exitFromQueue", 
    "fini", 
    "getCandidates", 
    "getCensoredComment", 
    "getComment", 
    "getConfirmDialogMeta", 
    "getCooldownTime", 
    "getExtra", 
    "getFlags", 
    "getID", 
    "getMembers", 
    "getPermissions", 
    "getPlayerInfo", 
    "getPlayers", 
    "getReadyStates", 
    "getRoster", 
    "getRosterType", 
    "getShowLeadershipNotification", 
    "getSlotState", 
    "getStats", 
    "getUnit", 
    "getVehiclesInfo", 
    "giveLeadership", 
    "hasLockedState", 
    "init", 
    "initEvents", 
    "invite", 
    "isDynamic", 
    "isInQueue", 
    "isPlayerJoined", 
    "isVehiclesReadyToBattle", 
    "kick", 
    "leave", 
    "lock", 
    "rejoin", 
    "resetPlayerReadiness", 
    "resetPlayerState", 
    "restore", 
    "setPlayerReady", 
    "setReserve", 
    "setRostersSlots", 
    "setVehicle", 
    "setVehicleList", 
    "showGUI", 
    "togglePlayerReadyAction", 
    "unit_onUnitExtraChanged", 
    "unit_onUnitFlagsChanged", 
    "unit_onUnitMembersListChanged", 
    "unit_onUnitPlayerAdded", 
    "unit_onUnitPlayerInfoChanged", 
    "unit_onUnitPlayerProfileVehicleChanged", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitPlayerVehDictChanged", 
    "unit_onUnitPlayersListChanged", 
    "unit_onUnitReadyMaskChanged", 
    "unit_onUnitRosterChanged", 
    "unit_onUnitSearchFlagsChanged", 
    "unit_onUnitSettingChanged", 
    "unit_onUnitSizeChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged", 
    "validateLevels"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._addClientUnitListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._assign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._buildPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._clearVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._createCooldownManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._createRequestProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._createRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._createVehicelsWatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._doStartBattleRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, flags, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._doStopBattleRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._getRequestHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._getRequestProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._getTimeLeftInIdle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._reassign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._removeClientUnitListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._resetPlayerReadiness

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._setReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._setVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._switchActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._switchRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity._unassign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.assign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.changeComment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.changeDivision

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.changeOpened

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.closeSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.doAutoSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.doBattleQueue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.doLeadershipNotificationShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getCandidates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getCensoredComment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getComment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getExtra

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getFlags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getMembers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getPlayers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getReadyStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getRoster

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getRosterType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getShowLeadershipNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getSlotState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getUnit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.giveLeadership

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.initEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.invite

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.isDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.isPlayerJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.isVehiclesReadyToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.kick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.lock

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.rejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.resetPlayerReadiness

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.resetPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.setPlayerReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.setReserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.setRostersSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.setVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.setVehicleList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitExtraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevFlags, nextFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitPlayerProfileVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitPlayerRoleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitPlayerVehDictChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitPlayersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitReadyMaskChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevMask, nextMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitSearchFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, opCode, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitSizeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehInvID, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntity.validateLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_doCreate", 
    "create", 
    "join", 
    "select", 
    "setAccountsToInvite"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint._doCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgr, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint.setAccountsToInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.ValidationResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ValidationResult(isValid, restriction, ctx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.ValidationResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.ValidationResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.ValidationResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.ValidationResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.ValidationResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.entity.ValidationResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity._CREATION_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.g_clanCache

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.g_eventDispatcher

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.entity.getStrongholdEventBattleModeSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios

### gui.prb_control.entities.stronghold.unit.entity.getStrongholdEventEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.entity.isLeaguesEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.isStrongholdsEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.partial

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.entity.prequeue_storage_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsValidator._createPlayerValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.prequeue_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.Response - **INHERITS** -> gui.shared.utils.requesters.abstract._Response (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.Response - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.Response.isSuccess (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.Response - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.Response.getExtraCode (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.Response - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.Response.getTxtString (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.Response - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.Response.getCode (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.Response - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.Response.getHeaders (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.Response - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.Response.getData (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity - **IMPORTS** -> gui.prb_control.items.unit_items (Runtime module namespace reference)
- gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager.processRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager.onResponseError (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager.stopRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager.onResponseWebReqID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.BaseExternalUnitWaitingManager._BaseExternalUnitWaitingManager__processResponse (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity - **IMPORTS** -> account_helpers (Runtime module namespace reference)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity - **IMPORTS** -> datetime (Runtime module namespace reference)
- gui.prb_control.entities.stronghold.unit.entity.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.IGameSessionController.isAdult (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.prb_control.entities.stronghold.unit.entity - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor - **INHERITS** -> gui.prb_control.entities.base.requester.IUnitRequestProcessor (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor.doRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor.doRawRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor.fini (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor.init (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor._sendRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor.doRequestChain (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitRequestProcessor._sendNextRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.DynamicRosterSettings - **INHERITS** -> gui.prb_control.items.unit_items.UnitRosterSettings (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.DynamicRosterSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.DynamicRosterSettings._extractSettings (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats.openedSlotsCount (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats._make (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats.legionariesInRoster (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats.curTotalLevel (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats.playersMatchingSlotsCount (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats.freeSlotsCount (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats._replace (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats._asdict (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats.readyCount (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats.levelsSeq (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats.clanMembersInRoster (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUnitStats.occupiedSlotsCount (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.FORTIFICATIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.FORTIFICATIONS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.FORTIFICATIONS.getDirection (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity._UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.setRostersSlots (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.restore (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.setVehicleList (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getReadyStates (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._reassign (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.resetPlayerReadiness (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._doStopBattleRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._removeClientUnitListeners (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getSlotState (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.initEvents (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.isDynamic (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.init (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.doBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.changeOpened (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.kick (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitReadyMaskChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getCooldownTime (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.invite (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getExtra (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getPlayers (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._assign (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._clearVehicle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.setReserve (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getStats (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.isVehiclesReadyToBattle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.giveLeadership (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getComment (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.changeComment (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._createRequestProcessor (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._getRequestHandlers (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._createVehicelsWatcher (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getCensoredComment (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.changeDivision (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getFlags (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._buildPermissions (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._isInCoolDown (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.lock (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitPlayersListChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._getRequestProcessor (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getVehiclesInfo (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._switchActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getMembers (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getShowLeadershipNotification (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.setVehicle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.togglePlayerReadyAction (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getRoster (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.closeSlot (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._doStartBattleRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getCandidates (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getRosterType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._createCooldownManager (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._setReady (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.addListener (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._addClientUnitListeners (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._unassign (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.doAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.validateLevels (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.doLeadershipNotificationShown (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._switchRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.getUnit (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.setPlayerReady (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitSizeChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._getTimeLeftInIdle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.assign (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._setVehicle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity._resetPlayerReadiness (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntity.unit_onUnitMembersListChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.stronghold.unit.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdJoinBattleCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdJoinBattleCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdJoinBattleCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdJoinBattleCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdJoinBattleCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler - **INHERITS** -> gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler._canDoAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler.showGUI (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler._sendBattleQueueRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdActionsHandler.exitFromPlayersMatchingMode (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserPermissions - **INHERITS** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint._StrongholdEntryPoint__cancelProcessingTimeout (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint._StrongholdEntryPoint__ctxProcessingTimeout (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint._StrongholdEntryPoint__clear (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint._StrongholdEntryPoint__startProcessingCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntryPoint.onUnitJoined (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.ResponseCodes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdDynamicRosterSettings - **INHERITS** -> gui.prb_control.items.unit_items.DynamicRosterSettings (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdDynamicRosterSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdDynamicRosterSettings._extractSettings (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdDynamicRosterSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdDynamicRosterSettings.getMinClanMembersCount (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.SlotVehicleFiltersUpdateCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.SlotVehicleFiltersUpdateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.SlotVehicleFiltersUpdateCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.SlotVehicleFiltersUpdateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.SlotVehicleFiltersUpdateCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.SlotVehicleFiltersUpdateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.SlotVehicleFiltersUpdateCtx.getCooldown (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesConstants - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUpdateCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUpdateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUpdateCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUpdateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUpdateCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUpdateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUpdateCtx.getCooldown (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdUpdateCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdUpdateCtx.getRev (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.setInitialDataAndStart (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.stop (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester._FrozenVehiclesRequester__defaultCache (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.canStart (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.getFrozenVehicles (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.getCache (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester._FrozenVehiclesRequester__subscribe (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester._onMessage (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.isCacheEmpty (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester._FrozenVehiclesRequester__onClosed (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester._FrozenVehiclesRequester__clearSubscription (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.removeFromFrozenVehicle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.isStarted (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.getUnfreezePrice (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.start (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester._FrozenVehiclesRequester__getChannelName (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.FrozenVehiclesRequester.getSparePartsBalance (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitBrowserEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity - **IMPORTS** -> time (Runtime module namespace reference)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdLeaveModeCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdLeaveModeCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdLeaveModeCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdLeaveModeCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdLeaveModeCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEventUnfreezeVehicleCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEventUnfreezeVehicleCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEventUnfreezeVehicleCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEventUnfreezeVehicleCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEventUnfreezeVehicleCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEventUnfreezeVehicleCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEventUnfreezeVehicleCtx.getRequestArgs (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.prb_control.entities.stronghold.unit.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.SelectResult._make (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.UnfreezeVehicleDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.UnfreezeVehicleDialogMeta - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnfreezeVehicleDialogMeta.getMessage (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdMatchmakingInfoCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdMatchmakingInfoCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdMatchmakingInfoCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdMatchmakingInfoCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdMatchmakingInfoCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitBrowserEntity (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity._loadUnit (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity._unloadUnit (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdBrowserEntity.init (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEventGetFrozenVehiclesCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEventGetFrozenVehiclesCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEventGetFrozenVehiclesCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEventGetFrozenVehiclesCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEventGetFrozenVehiclesCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint._doCreate (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint.setAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity - **IMPORTS** -> gui.prb_control.settings (Runtime module namespace reference)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdConfirmDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.getState (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings._StrongholdSettings__setHeader (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.isValid (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings._StrongholdSettings__makeDiff (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.forceCleanData (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings._StrongholdSettings__validateData (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.fini (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings._StrongholdSettings__setData (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings._StrongholdSettings__strongholdDataProxy (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.getReserveOrder (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.getTimer (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings._StrongholdSettings__setReadyButtonEnabled (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings._StrongholdSettings__setState (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings._StrongholdSettings__setTimer (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings._StrongholdSettings__setReserve (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.getHeader (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.getReserve (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.updateData (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.init (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.clearSelectedReserves (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.isFirstBattle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.isStrongholdUnitFreezed (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.isSortie (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.getData (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.getSlotsInPlayersMatching (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdSettings.isPlayersMatchingAvailable (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity - **IMPORTS** -> gui.prb_control.formatters.messages (Runtime module namespace reference)
- gui.prb_control.entities.stronghold.unit.entity.UNIT_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.UnitBrowserEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.requestSlotVehicleFilters (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.isFirstBattle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__isMatchmakingTimerLoopExist (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.isStrongholdSettingsValid (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__isAnyPlayerEquipmentCommander (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__checkBattleMode (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__unfreezeVehicleRequestCallback (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._hasInArenaMembers (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.requestMaintenanceUpdate (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.setVehiclesFilter (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__calculatePeripheryTimeHelper (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__frozenVehiclesUpdated (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.onUnitErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.init (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.doBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.changeOpened (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.isStrongholdUnitFreezed (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__getEventFrozenVehicles (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__isStrongholdEventEnabled (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.setVehicleTypeFilter (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.onUnfreezeVehicleInSlot (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._convertUTCStructToLocalTimestamp (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._getCurrentUTCTime (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.getIsStrongholdEventEnabled (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__isEquipmentRoleChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.getSecondsCountInPlayersMatching (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__onUpdateHeader (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.setReserve (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.getStrongholdSettings (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__onExternalLegionariesMatchingToggle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._getUnitRevision (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__cancelMatchmakingTimer (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._getRequestHandlers (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.exitFromPlayersMatchingMode (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.hasEventFrozenVehicles (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__onUnfreezeVehicleDialogCallback (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._buildPermissions (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__onParentControlNotify (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._updateMatchmakingTimer (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__onUpdateReserve (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._showUnitActionNames (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.isPlayersMatchingAvailable (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__frozenVehiclesReceived (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.stopPlayersMatching (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.getRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._getRequestProcessor (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__processResponseMessage (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.onUnitResponseReceived (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.isStrongholdUnitWaitingForData (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.animationNotAvailable (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__checkStrongholdEvent (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._onPlayersMatchingDataUpdated (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._buildPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.getEventFrozenVehicles (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.unsetReserve (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.strongholdDataChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.inPlayersMatchingMode (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._isInQueue (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__onCommanderChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.SH_REQUEST_COOLDOWN (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.getCandidates (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.canShowStrongholdsBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.isSortie (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.requestUpdateStronghold (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__doClockworkLogic (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__updateRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__onUpdateTimer (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__onReadyButtonEnabled (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__onUpdateState (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._isPlayerInSlot (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._buildStats (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.unit_onUnitFlagsChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.setEquipmentCommander (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.onUnitNotifyReceived (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.canShowMaintenance (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.getSlotsInPlayersMatching (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.initEvents (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.request (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.forceTimerEvent (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.updateStrongholdData (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._StrongholdEntity__onStrongholdUpdate (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.getMatchmakingInfo (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity._getClanMembers (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.getSlotFilters (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.assign (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.unit_onUnitMembersListChanged (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.level (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions - **INHERITS** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions.isClanSubLead (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions.isClanStaffOfficer (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions.isNotFreezed (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions.canChangeConsumables (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions.canSetVehicle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions.canChangeExtraEquipmentRole (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions.isClanLead (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions.isInIdle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions.isEquipmentCommander (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions.canChangeUnitState (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.StrongholdPermissions.canReassignToSlot (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitBrowserEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity._UnitIntroEntity (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.entity.UnitBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitBrowserEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitBrowserEntity.getBrowser (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.UnitBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.entity.UnitBrowserEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)