# gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room
- **Objects:** 309
- **Updated:** 2026-12-02 11:01:24

## Objects

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/stronghold_battle_room.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "CTRL_ENTITY_TYPE", 
    "ChangeVehTypesInSlotFilterCtx", 
    "ChangeVehiclesInSlotFilterCtx", 
    "EVENT_BUS_SCOPE", 
    "FILTER_STATE", 
    "FORTIFICATIONS", 
    "FORTIFICATION_ALIASES", 
    "FUNCTIONAL_FLAG", 
    "FortClanBattleRoomMeta", 
    "GUI_ITEM_TYPE", 
    "GUI_SETTINGS", 
    "IAppLoader", 
    "IBrowserController", 
    "IItemsCache", 
    "IStrongholdListener", 
    "IUnitListener", 
    "MinimapGrid", 
    "MinimapLobby", 
    "POP_UP_CRITERIA", 
    "PREBATTLE_TYPE", 
    "PREBATTLE_TYPE_NAMES", 
    "REQUISITION_TYPE", 
    "SFViewLoadParams", 
    "SetReserveUnitCtx", 
    "StrongholdActionButtonStateVO", 
    "StrongholdBattleRoom", 
    "TOOLTIPS", 
    "UNIT_OP", 
    "UnsetReserveUnitCtx", 
    "UsersInfoHelper", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "channel_num_gen", 
    "createStrongholdsWebHandlers", 
    "dependency", 
    "events", 
    "events_dispatcher", 
    "g_messengerEvents", 
    "g_strongholdSoundController", 
    "getStrongholdChangeModeUrl", 
    "getViewName", 
    "hasNationGroup", 
    "i18n", 
    "int2roman", 
    "iterVehTypeCDsInNationGroup", 
    "makeHtmlString", 
    "makeSortieVO", 
    "makeStrongholdVehicleVO", 
    "makeStrongholdsSlotsVOs", 
    "makeTooltip", 
    "rally_dps", 
    "settings", 
    "time_utils", 
    "viewitems", 
    "vo_converters", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CTRL_ENTITY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehTypesInSlotFilterCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ChangeVehTypesInSlotFilterCtx__slotIdx", 
    "_ChangeVehTypesInSlotFilterCtx__vehTypes", 
    "getCooldown", 
    "getRequestType", 
    "getSlotIdx", 
    "getVehTypes"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehTypesInSlotFilterCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehTypesInSlotFilterCtx"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehTypesInSlotFilterCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehTypesInSlotFilterCtx"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehTypesInSlotFilterCtx.getSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehTypesInSlotFilterCtx"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehTypesInSlotFilterCtx.getVehTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehTypesInSlotFilterCtx"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehiclesInSlotFilterCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ChangeVehiclesInSlotFilterCtx__slotIdx", 
    "_ChangeVehiclesInSlotFilterCtx__vehicles", 
    "getCooldown", 
    "getRequestType", 
    "getSlotIdx", 
    "getVehicles"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehiclesInSlotFilterCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehiclesInSlotFilterCtx"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehiclesInSlotFilterCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehiclesInSlotFilterCtx"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehiclesInSlotFilterCtx.getSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehiclesInSlotFilterCtx"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehiclesInSlotFilterCtx.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehiclesInSlotFilterCtx"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FILTER_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG", 
    "VEHICLE_TYPES"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FORTIFICATIONS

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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FORTIFICATIONS.getDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FORTIFICATIONS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FORTIFICATION_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "CLAN_BATTLE_BATTLE_TODAY", 
    "CLAN_BATTLE_BATTLE_TOMORROW", 
    "CLAN_BATTLE_BEGINS", 
    "CLAN_BATTLE_DEFENCE", 
    "CLAN_BATTLE_IS_IN_BATTLE", 
    "CLAN_BATTLE_OFFENCE", 
    "DISCONNECT_VIEW_ALIAS", 
    "DISCONNECT_VIEW_LINCKAGE", 
    "FLASH_ALIASES", 
    "FORT_BATTLE_RESULTS_WINDOW_ALIAS", 
    "FORT_BATTLE_RESULTS_WINDOW_UI", 
    "FORT_BATTLE_ROOM_LIST_VIEW_PY", 
    "FORT_BATTLE_ROOM_LIST_VIEW_UI", 
    "FORT_BATTLE_ROOM_VIEW_PY", 
    "FORT_BATTLE_ROOM_VIEW_UI", 
    "FORT_BATTLE_ROOM_WINDOW_ALIAS", 
    "FORT_BATTLE_ROOM_WINDOW_UI", 
    "FORT_CLAN_BATTLE_LIST_VIEW_PY", 
    "FORT_CLAN_BATTLE_LIST_VIEW_UI", 
    "FORT_CLAN_BATTLE_ROOM_VIEW_PY", 
    "FORT_CLAN_BATTLE_ROOM_VIEW_UI", 
    "FORT_CLAN_STATISTICS_WINDOW_ALIAS", 
    "FORT_CLAN_STATISTICS_WINDOW_UI", 
    "FORT_FITTING_SELECT_POPOVER_UI", 
    "FORT_FIXED_PLAYERS_WINDOW_ALIAS", 
    "FORT_RESERVE_SELECT_POPOVER_ALIAS", 
    "FORT_VEHICLE_SELECT_POPOVER_ALIAS", 
    "FORT_VEHICLE_SELECT_POPOVER_UI", 
    "MAIN_VIEW_ALIAS", 
    "MAIN_VIEW_LINKAGE", 
    "PYTHON_ALIASES", 
    "STATES", 
    "STATE_BUILDING", 
    "STATE_FOUNDATION", 
    "STATE_FOUNDATION_DEF", 
    "STATE_TROWEL", 
    "STRONGHOLD_BATTLE_ROOM_LIST_VIEW_PY", 
    "STRONGHOLD_BATTLE_ROOM_LIST_VIEW_UI", 
    "STRONGHOLD_BATTLE_ROOM_VIEW_PY", 
    "STRONGHOLD_BATTLE_ROOM_VIEW_UI", 
    "STRONGHOLD_BATTLE_ROOM_WINDOW_ALIAS", 
    "STRONGHOLD_SEND_INVITES_WINDOW_PY", 
    "STRONGHOLD_SEND_INVITES_WINDOW_UI", 
    "STRONGHOLD_VIEW_ALIAS", 
    "STRONGHOLD_VIEW_UI"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FUNCTIONAL_FLAG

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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "as_setBattleRoomDataS", 
    "as_setConfigureButtonStateS", 
    "as_setDirectionS", 
    "as_setFiltersDataS", 
    "as_setOpenedS", 
    "as_setReservesDataS", 
    "as_setReservesEnabledS", 
    "as_setTableHeaderS", 
    "as_setTimerDeltaS", 
    "as_updateReadyDirectionsS", 
    "as_updateReadyStatusS", 
    "as_updateTeamHeaderTextS", 
    "onFiltersChange", 
    "onTimerAlert", 
    "onUnfrozenVehicleSlotClick", 
    "openConfigureWindow", 
    "resetFilters", 
    "toggleRoomStatus"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
  ]
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_setBattleRoomDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_setConfigureButtonStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_setDirectionS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, animationNotAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_setFiltersDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_setOpenedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonLabel, statusLabel, tooltipLabel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_setReservesDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reservesData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_setReservesEnabledS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_setTableHeaderS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_setTimerDeltaS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_updateReadyDirectionsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_updateReadyStatusS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mineValue, enemyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_updateTeamHeaderTextS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.onFiltersChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.onTimerAlert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.onUnfrozenVehicleSlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.openConfigureWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.resetFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.toggleRoomStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader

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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addFilterHandler", 
    "delBrowser", 
    "getAllBrowsers", 
    "getBrowser", 
    "load", 
    "onBrowserAdded", 
    "onBrowserDeleted", 
    "removeFilterHandler"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController.addFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController.delBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController.getAllBrowsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController.removeFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "onCommanderIsReady", 
    "onEventFrozenVehiclesChanged", 
    "onPlayersMatching", 
    "onSlotVehileFiltersChanged", 
    "onStrongholdDataChanged", 
    "onStrongholdDoBattleQueue", 
    "onStrongholdMaintenance", 
    "onStrongholdOnReadyStateChanged", 
    "onUpdateHeader", 
    "onUpdateReserve", 
    "onUpdateState", 
    "onUpdateTimer"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onCommanderIsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isReady)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onEventFrozenVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onPlayersMatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayersMatchingInProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onSlotVehileFiltersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onStrongholdDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header, isFirstBattle, reserve, reserveOrder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onStrongholdDoBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFirstBattle, readyButtonEnabled, reserveOrder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onStrongholdMaintenance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onStrongholdOnReadyStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onUpdateHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header, isFirstBattle, isUnitFreezed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onUpdateReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve, reserveOrder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onUpdateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onUpdateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "onUnitCurfewChanged", 
    "onUnitErrorReceived", 
    "onUnitExtraChanged", 
    "onUnitFlagsChanged", 
    "onUnitMembersListChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerBecomeCreator", 
    "onUnitPlayerEnterOrLeaveArena", 
    "onUnitPlayerInfoChanged", 
    "onUnitPlayerNoLongerCreator", 
    "onUnitPlayerOnlineStatusChanged", 
    "onUnitPlayerProfileVehicleChanged", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerRolesChanged", 
    "onUnitPlayerStateChanged", 
    "onUnitPlayerVehDictChanged", 
    "onUnitPlayersListChanged", 
    "onUnitRejoin", 
    "onUnitRosterChanged", 
    "onUnitSearchFlagsChanged", 
    "onUnitSettingChanged", 
    "onUnitSizeChanged", 
    "onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.listener.IUnitIntroListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitCurfewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitExtraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extra)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerBecomeCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerEnterOrLeaveArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerNoLongerCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerOnlineStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerProfileVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerRolesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo, pPermissions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerVehDictChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitRejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitSearchFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, opCode, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitSizeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vInfos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "addCommand", 
    "as_addMessageS", 
    "as_setJoinedS", 
    "removeController", 
    "setActive", 
    "setClick", 
    "setController", 
    "setMapId", 
    "settingsCore"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MinimapGridMeta.MinimapGridMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid.addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid.as_addMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid.as_setJoinedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid.removeController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid.setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid.setClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid.setController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid.setMapId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_MinimapLobby__getTeamColor", 
    "_dispose", 
    "_populate", 
    "build", 
    "onSettingsChanging", 
    "setArena", 
    "setConfig", 
    "setEmpty", 
    "setMap", 
    "setMinimapData", 
    "setPlayerTeam", 
    "settingsCore", 
    "swapTeams"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby._MinimapLobby__getTeamColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby.setArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby.setConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cfg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby.setEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby.setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby.setMinimapData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaID, playerTeam, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby.setPlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby.swapTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.POP_UP_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.PREBATTLE_TYPE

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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.REQUISITION_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

REQUISITION

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.SFViewLoadParams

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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.SetReserveUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SetReserveUnitCtx__isRemove", 
    "_SetReserveUnitCtx__reserveID", 
    "getIsRemove", 
    "getRequestType", 
    "getReserveID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.SetReserveUnitCtx.getIsRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.SetReserveUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.SetReserveUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.SetReserveUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.SetReserveUnitCtx.getReserveID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.SetReserveUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdActionButtonStateVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getArenaStateStr", 
    "_getLabel", 
    "_getUnitReadyMessage", 
    "_notInSlotMessage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.ActionButtonStateVO"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdActionButtonStateVO._getArenaStateStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdActionButtonStateVO"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdActionButtonStateVO._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdActionButtonStateVO"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdActionButtonStateVO._getUnitReadyMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdActionButtonStateVO"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdActionButtonStateVO._notInSlotMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdActionButtonStateVO"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 77, 
  "attribute_names": [
    "TIMER_GLOW_COLORS", 
    "_StrongholdBattleRoom__destroyChangeModeWindow", 
    "_StrongholdBattleRoom__forceUpdateBuildings", 
    "_StrongholdBattleRoom__getClientID", 
    "_StrongholdBattleRoom__onFightButtonUpdated", 
    "_StrongholdBattleRoom__onReserveSelectHandler", 
    "_StrongholdBattleRoom__onUpdateFilterVehicles", 
    "_StrongholdBattleRoom__onUserDataChanged", 
    "_StrongholdBattleRoom__onUserStatusUpdated", 
    "_StrongholdBattleRoom__packFilterItem", 
    "_StrongholdBattleRoom__packFiltersData", 
    "_StrongholdBattleRoom__packTypeFiltersItems", 
    "_StrongholdBattleRoom__postMinimiseFilterUpdate", 
    "_StrongholdBattleRoom__setFilters", 
    "_StrongholdBattleRoom__setMemberStatus", 
    "_StrongholdBattleRoom__setReadyStatus", 
    "_StrongholdBattleRoom__setVehicles", 
    "_StrongholdBattleRoom__unitActive", 
    "_StrongholdBattleRoom__updateReserve", 
    "_StrongholdBattleRoom__validateNationGroup", 
    "_closeSendInvitesWindow", 
    "_dispose", 
    "_getVehicleSelectorDescription", 
    "_makeFortClanBattleRoomVO", 
    "_onCacheResync", 
    "_onMatchmakingTimerChanged", 
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "_populate", 
    "_rebuildCandidatesDP", 
    "_selectReserve", 
    "_setActionButtonState", 
    "_updateBuildings", 
    "_updateConfigureButtonState", 
    "_updateMembersData", 
    "_updateMiniMapData", 
    "_updateOpenRoomBattleState", 
    "_updateRallyData", 
    "_updateReadyDirections", 
    "_updateReserves", 
    "_updateTableHeader", 
    "_updateTitle", 
    "appLoader", 
    "browserCtrl", 
    "chooseVehicleRequest", 
    "initCandidatesDP", 
    "invalidateStrongholdWaiting", 
    "inviteFriendRequest", 
    "isPlayerInUnit", 
    "itemsCache", 
    "onEventFrozenVehiclesChanged", 
    "onFiltersChange", 
    "onSlotVehileFiltersChanged", 
    "onStrongholdDataChanged", 
    "onStrongholdDoBattleQueue", 
    "onStrongholdMaintenance", 
    "onStrongholdOnReadyStateChanged", 
    "onTimerAlert", 
    "onUnfrozenVehicleSlotClick", 
    "onUnitFlagsChanged", 
    "onUnitMembersListChanged", 
    "onUnitPlayerStateChanged", 
    "onUnitPlayersListChanged", 
    "onUnitRejoin", 
    "onUnitSettingChanged", 
    "onUnitVehiclesChanged", 
    "onUpdateHeader", 
    "onUpdateReserve", 
    "onUpdateState", 
    "onUpdateTimer", 
    "openConfigureWindow", 
    "resetFilters", 
    "setProxy", 
    "toggleRoomStatus"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.TIMER_GLOW_COLORS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__destroyChangeModeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__forceUpdateBuildings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__getClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__onFightButtonUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__onReserveSelectHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__onUpdateFilterVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__onUserDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__onUserStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__packFilterItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__packFiltersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__packTypeFiltersItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__postMinimiseFilterUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex, filterState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__setMemberStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__setReadyStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__setVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__unitActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__updateReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupType, reserveData, slotIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__validateNationGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._closeSendInvitesWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._getVehicleSelectorDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._makeFortClanBattleRoomVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapId, headerDescr, mineClanName, enemyClanName, waitForBattleDescr, isMapEnabled, isBattleTimerVisible, isSortie)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._onMatchmakingTimerChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._onUnregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._rebuildCandidatesDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._selectReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._setActionButtonState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._updateBuildings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentBattle, enemyClan, battleIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._updateConfigureButtonState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFirstBattle, readyButtonEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._updateMembersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._updateMiniMapData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentBattle, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._updateOpenRoomBattleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._updateRallyData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._updateReadyDirections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, readyButtonEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._updateReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve, reserveOrder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._updateTableHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxPlayerCount, maxLegCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._updateTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSortie, direction, resourceMultiplier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.chooseVehicleRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.initCandidatesDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.invalidateStrongholdWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.inviteFriendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

**Additional Topics:** Social Features and Communication

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.isPlayerInUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onEventFrozenVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onFiltersChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onSlotVehileFiltersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onStrongholdDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header, isFirstBattle, reserve, reserveOrder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onStrongholdDoBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFirstBattle, readyButtonEnabled, reserveOrder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onStrongholdMaintenance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onStrongholdOnReadyStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onTimerAlert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUnfrozenVehicleSlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUnitMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUnitPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUnitPlayersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUnitRejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUnitSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, opCode, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vInfos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUpdateHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header, isFirstBattle, isUnitFreezed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUpdateReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve, reserveOrder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUpdateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUpdateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.openConfigureWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.resetFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.setProxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.toggleRoomStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UNIT_OP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ADD_PLAYER", 
    "ARENA_TYPE", 
    "CHANGE_ROLE", 
    "CLEAR_SEARCH_FLAGS", 
    "CLEAR_VEHICLE", 
    "CLOSE_SLOT", 
    "DEL_MEMBER", 
    "DEL_PLAYER_PROFILE", 
    "ESTIMATED_TIME_IN_QUEUE", 
    "EXTRAS_RESET", 
    "EXTRAS_UPDATE", 
    "GAMEPLAYS_MASK", 
    "GIVE_LEADERSHIP", 
    "MODAL_TIMESTAMP", 
    "OPEN_SLOT", 
    "READY_MASK", 
    "REMOVE_PLAYER", 
    "REMOVE_SEARCH_FLAGS", 
    "SET_COMMENT", 
    "SET_MEMBER", 
    "SET_PLAYER_PROFILE", 
    "SET_SEARCH_FLAGS", 
    "SET_SLOT", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "SQUAD_SIZE", 
    "UNIT_FLAGS", 
    "VEHICLE_DICT"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UnsetReserveUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_UnsetReserveUnitCtx__isRemove", 
    "_UnsetReserveUnitCtx__reserveID", 
    "getIsRemove", 
    "getRequestType", 
    "getReserveID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UnsetReserveUnitCtx.getIsRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UnsetReserveUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UnsetReserveUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UnsetReserveUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UnsetReserveUnitCtx.getReserveID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UnsetReserveUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_rqCtrl", 
    "buildGuiUserData", 
    "clear", 
    "fini", 
    "getContact", 
    "getGuiUserData", 
    "getGuiUserDataWithStatus", 
    "getGuiUserName", 
    "getGuiUserRating", 
    "getUserClanAbbrev", 
    "getUserName", 
    "getUserRating", 
    "getUserRegionCode", 
    "getUserTags", 
    "lobbyContext", 
    "onUserClanAbbrevsReceived", 
    "onUserNamesReceived", 
    "onUserRatingsReceived", 
    "proto", 
    "syncUsersInfo", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.buildGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.getContact

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.getGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.getGuiUserDataWithStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.getGuiUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.getGuiUserRating

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.getUserClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.getUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.getUserRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.getUserRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.getUserTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, igrType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.onUserClanAbbrevsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, abbrevs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.onUserNamesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.onUserRatingsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ratings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.syncUsersInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.WindowLayer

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

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.createStrongholdsWebHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (onBrowserOpen=, onBrowserClose=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.g_strongholdSoundController

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController"
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.getStrongholdChangeModeUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.getViewName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewAlias, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.hasNationGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCompactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.iterVehTypeCDsInNationGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (requestVehTypeCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.makeSortieVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.makeStrongholdVehicleVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.makeStrongholdsSlotsVOs

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby - **INHERITS** -> gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby.swapTeams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby.setMinimapData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby.setMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby.setPlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby.setArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby.setConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby.setEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby._MinimapLobby__getTeamColor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapLobby.build (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FILTER_STATE - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitIntroListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitVehiclesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerNoLongerCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerEnterOrLeaveArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitSizeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitMembersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerRolesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerBecomeCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitRosterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitRejoin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitCurfewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitExtraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitErrorReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitFlagsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IUnitListener.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid - **INHERITS** -> gui.Scaleform.daapi.view.meta.MinimapGridMeta.MinimapGridMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid.removeController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid.setMapId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid.addCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid.setClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid.as_setJoinedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid.as_addMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.MinimapGrid.setController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onStrongholdDataChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onCommanderIsReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onEventFrozenVehiclesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onStrongholdOnReadyStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onPlayersMatching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onUpdateHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onUpdateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onStrongholdMaintenance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onUpdateReserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onStrongholdDoBattleQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onUpdateTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IStrongholdListener.onSlotVehileFiltersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.rally.vo_converters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.SetReserveUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.SetReserveUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.SetReserveUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.SetReserveUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.SetReserveUnitCtx.getIsRemove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.SetReserveUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.SetReserveUnitCtx.getReserveID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room - **IMPORTS** -> messenger.ext.channel_num_gen (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CTRL_ENTITY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UnsetReserveUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UnsetReserveUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UnsetReserveUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UnsetReserveUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UnsetReserveUnitCtx.getIsRemove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UnsetReserveUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UnsetReserveUnitCtx.getReserveID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.onUserClanAbbrevsReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.getGuiUserData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.getGuiUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.onUserRatingsReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.getGuiUserDataWithStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.syncUsersInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.getUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.onUserNamesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.getUserRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.getUserClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.getUserTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.buildGuiUserData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.getGuiUserRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.getUserRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.UsersInfoHelper.getContact (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehTypesInSlotFilterCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehTypesInSlotFilterCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehTypesInSlotFilterCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehTypesInSlotFilterCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehTypesInSlotFilterCtx.getVehTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehTypesInSlotFilterCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehTypesInSlotFilterCtx.getCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehTypesInSlotFilterCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehTypesInSlotFilterCtx.getSlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room - **IMPORTS** -> messenger.gui.events_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehiclesInSlotFilterCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehiclesInSlotFilterCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehiclesInSlotFilterCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehiclesInSlotFilterCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehiclesInSlotFilterCtx.getCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehiclesInSlotFilterCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehiclesInSlotFilterCtx.getVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehiclesInSlotFilterCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.ChangeVehiclesInSlotFilterCtx.getSlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **INHERITS** -> gui.Scaleform.daapi.view.meta.FortClanBattleRoomMeta.FortClanBattleRoomMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **INHERITS** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onTimerAlert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._updateReadyDirections (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.openConfigureWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onEventFrozenVehiclesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.TIMER_GLOW_COLORS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__packFiltersData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._onMatchmakingTimerChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.chooseVehicleRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUnitMembersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__setReadyStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._rebuildCandidatesDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUpdateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__onFightButtonUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._updateTableHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUnitFlagsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__setVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUnitVehiclesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.resetFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.initCandidatesDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.isPlayerInUnit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._setActionButtonState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.setProxy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__onUpdateFilterVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.toggleRoomStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__setFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__destroyChangeModeWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.invalidateStrongholdWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__onReserveSelectHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__onUserStatusUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onSlotVehileFiltersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onStrongholdDoBattleQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onStrongholdDataChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUpdateReserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._updateConfigureButtonState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._updateTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._updateOpenRoomBattleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._makeFortClanBattleRoomVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__updateReserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__packFilterItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUnfrozenVehicleSlotClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__postMinimiseFilterUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._updateMembersData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__getClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUpdateHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._updateMiniMapData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onStrongholdMaintenance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._selectReserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__onUserDataChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__packTypeFiltersItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._getVehicleSelectorDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._updateReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUnitPlayersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUnitRejoin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUnitSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__setMemberStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._updateRallyData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.inviteFriendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__forceUpdateBuildings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onStrongholdOnReadyStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__validateNationGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._updateBuildings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._closeSendInvitesWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom._StrongholdBattleRoom__unitActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onUpdateTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdBattleRoom.onFiltersChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room - **IMPORTS** -> gui.prb_control.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FORTIFICATIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FORTIFICATIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FORTIFICATIONS.getDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.onTimerAlert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_setBattleRoomDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.openConfigureWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.resetFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_setReservesDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_updateReadyStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_setFiltersDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_updateTeamHeaderTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_setTableHeaderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_setConfigureButtonStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.toggleRoomStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_updateReadyDirectionsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_setDirectionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_setReservesEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_setOpenedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.as_setTimerDeltaS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.onUnfrozenVehicleSlotClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FortClanBattleRoomMeta.onFiltersChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.changeSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.createBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.attachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.createLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.detachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.showLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.syncCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.getApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.handleKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdActionButtonStateVO - **INHERITS** -> gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.ActionButtonStateVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdActionButtonStateVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdActionButtonStateVO._notInSlotMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdActionButtonStateVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdActionButtonStateVO._getLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdActionButtonStateVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdActionButtonStateVO._getUnitReadyMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdActionButtonStateVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.StrongholdActionButtonStateVO._getArenaStateStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.FORTIFICATION_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController.getBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.stronghold_battle_room.IBrowserController.delBrowser (Runtime class dictionary)