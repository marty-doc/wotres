# gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover
- **Objects:** 350
- **Updated:** 2026-12-02 11:01:23

## Objects

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/fort_vehicle_select_popover.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "CSVehicleSelectEvent", 
    "CYBERSPORT", 
    "FORTIFICATIONS", 
    "FortVehicleSelectPopover", 
    "FortVehicleSelectPopoverMeta", 
    "FrozenVehiclesConstants", 
    "IItemsCache", 
    "IUnitListener", 
    "MENU", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "StrongholdEvent", 
    "TOOLTIPS", 
    "VEHICLE_TYPES_ORDER", 
    "VEH_COMPARE", 
    "Vehicle", 
    "VehicleSelectorBase", 
    "_IGNORED_VEHICLE_STATES", 
    "absolute_import", 
    "convertState", 
    "dependency", 
    "getButtonsAssetPath", 
    "getSmallIconPath", 
    "getTypeSmallIconPath", 
    "getVehicleCriteria", 
    "makeHtmlString", 
    "makeString", 
    "makeTooltip", 
    "packHeaderColumnData", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.CSVehicleSelectEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "VEHICLE_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FORTIFICATIONS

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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FORTIFICATIONS.getDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FORTIFICATIONS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_FortVehicleSelectPopover__createFilterToggles", 
    "_FortVehicleSelectPopover__getAssetPath", 
    "_FortVehicleSelectPopover__getIsVehicleFrozen", 
    "_FortVehicleSelectPopover__getIsVehicleReady", 
    "_FortVehicleSelectPopover__initControls", 
    "_dispose", 
    "_getHeader", 
    "_initFilter", 
    "_isSelected", 
    "_makeVehicleVOAction", 
    "_parseFilters", 
    "_populate", 
    "addButtonClicked", 
    "applyFilters", 
    "initFilters", 
    "itemsCache", 
    "onFilterChange", 
    "onFrozenChange", 
    "setVehicleSelected", 
    "updateAddButtonLabel", 
    "updateData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta", 
    "gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._FortVehicleSelectPopover__createFilterToggles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._FortVehicleSelectPopover__getAssetPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._FortVehicleSelectPopover__getIsVehicleFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._FortVehicleSelectPopover__getIsVehicleReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._FortVehicleSelectPopover__initControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._initFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._isSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entry)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._makeVehicleVOAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._parseFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.addButtonClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.applyFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nation, vehicleType, level, isMain, hangarOnly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.initFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.onFilterChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.onFrozenChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.setVehicleSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, autoClose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.updateAddButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS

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

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.getSmallIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.makeString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.packHeaderColumnData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **INHERITS** -> gui.Scaleform.daapi.view.meta.FortVehicleSelectPopoverMeta.FortVehicleSelectPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_selector_base.VehicleSelectorBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.setVehicleSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._makeVehicleVOAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._isSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._FortVehicleSelectPopover__getIsVehicleReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.initFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._parseFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.updateAddButtonLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.onFilterChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.addButtonClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._FortVehicleSelectPopover__getAssetPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._getHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._initFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._FortVehicleSelectPopover__initControls (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._FortVehicleSelectPopover__createFilterToggles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.applyFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover._FortVehicleSelectPopover__getIsVehicleFrozen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopover.onFrozenChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FORTIFICATIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FORTIFICATIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FORTIFICATIONS.getDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.CSVehicleSelectEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.typeDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.roleLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.radio (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.lastCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isGroupReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.roleActions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.consumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.initCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.clanLock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.optDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.postProgression (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.tags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._buildCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.searchableUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isSelected (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.mayRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.miscAttrs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.setOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPurchased (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.bonuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.buyPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.canSell (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isWotPlus (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isInBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.lock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCollectible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.engine (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isInUnit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.iconContour (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.battleBoosters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.repairCost (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.setupLayouts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.discountPercentage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasConsumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isScout (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.restorePrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.longUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isXPToTman (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.setCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.typeUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.clearCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isFavorite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.iconSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasLockMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isObserver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.unlockedBy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.canTradeIn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isExternalRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isBroken (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.crew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRented (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isSecret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentCompensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.canTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getRentPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.groupIDs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTelecom (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.health (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.invID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRentable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasShells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isFullyElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.modules (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.iconUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.minRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getShopIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.xp (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.shells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isDisabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.mayRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isCrewFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAlive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.compactDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.battleAbilities (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.fuelTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.fullDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.copyCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.crewIndices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._sortByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.hasCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.modelState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isModeHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.minRentPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.shortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.vehicle_select_popover_base.VehicleSelectPopoverBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopoverMeta.onFilterChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FortVehicleSelectPopoverMeta.onFrozenChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.StrongholdEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase._updateFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase._initFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase.getFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase._makeVehicleVOAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase._updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VehicleSelectorBase._parseFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.CYBERSPORT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.CYBERSPORT - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.CYBERSPORT.window_unit_message_invalidlevelerror (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VEH_COMPARE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VEH_COMPARE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.VEH_COMPARE.cartpopover_configurationtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitIntroListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitVehiclesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerNoLongerCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerEnterOrLeaveArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitSizeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitMembersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerRolesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerBecomeCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitRosterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitRejoin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitCurfewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitExtraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitErrorReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitFlagsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.IUnitListener.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.fort_vehicle_select_popover.FrozenVehiclesConstants - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)