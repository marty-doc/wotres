# gui.Scaleform.daapi.view.lobby.fortifications.vo_converters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.fortifications.vo_converters
- **Objects:** 32
- **Updated:** 2026-12-02 11:01:24

## Objects

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/vo_converters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BitmaskHelper", 
    "FILTER_STATE", 
    "FORTIFICATIONS", 
    "FrozenVehiclesConstants", 
    "MAX_PLAYER_COUNT_ALL", 
    "PLAYER_GUI_STATUS", 
    "VEHICLE_CLASS_NAME", 
    "_convertVehClassNamesToState", 
    "_updateStrongholdEventVehicleVO", 
    "absolute_import", 
    "disableCanBeTakenButtonInSlots", 
    "g_clanCache", 
    "i18n", 
    "makeSlotsVOs", 
    "makeSortieVO", 
    "makeStrongholdVehicleVO", 
    "makeStrongholdsSlotsVOs", 
    "makeTotalLevelLabel", 
    "makeUnitStateLabel", 
    "makeVehicleVO", 
    "setFreezedInSlots", 
    "settings"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "getSetBitIndexes", 
    "getSetBitsCount", 
    "hasAllBitsSet", 
    "hasAnyBitSet", 
    "isBitSet", 
    "iterateInt64SetBitsIndexes", 
    "iterateSetBitsIndexes", 
    "remove", 
    "removeIfHas"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.addIfNot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.getSetBitIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.getSetBitsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.hasAllBitsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.hasAnyBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.isBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, bitIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.iterateInt64SetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.iterateSetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.removeIfHas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.FILTER_STATE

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

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.FORTIFICATIONS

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

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.FORTIFICATIONS.getDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.FORTIFICATIONS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.FrozenVehiclesConstants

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

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.MAX_PLAYER_COUNT_ALL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.PLAYER_GUI_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BATTLE", 
    "CREATOR", 
    "LOCKED", 
    "NORMAL", 
    "READY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.VEHICLE_CLASS_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters._convertVehClassNamesToState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehClassNames)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters._updateStrongholdEventVehicleVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleVO, frozenVehicles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.disableCanBeTakenButtonInSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slots)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.g_clanCache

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

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.makeSlotsVOs

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.makeSortieVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.makeStrongholdVehicleVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.makeStrongholdsSlotsVOs

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.makeTotalLevelLabel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.makeUnitStateLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (unitState)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.makeVehicleVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.setFreezedInSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slots)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.FILTER_STATE - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.FORTIFICATIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.FORTIFICATIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.FORTIFICATIONS.getDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.add (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.isBitSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.removeIfHas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.addIfNot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.PLAYER_GUI_STATUS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters - **IMPORTS** -> gui.prb_control.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.VEHICLE_CLASS_NAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.FrozenVehiclesConstants - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)