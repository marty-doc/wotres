# gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover
- **Objects:** 57
- **Updated:** 2026-12-02 11:01:22

## Objects

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/FortReserveSelectPopover.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ARTILLERY_STRIKE", 
    "CSReserveSelectEvent", 
    "FITTING_TYPES", 
    "FittingSelectPopoverMeta", 
    "FortReserveSelectPopover", 
    "IItemsCache", 
    "INSPIRATION", 
    "IUnitListener", 
    "R", 
    "RESERVE_PARAMS_LIST", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "formatters", 
    "logging", 
    "params_helper", 
    "text_styles", 
    "vo_converters"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.ARTILLERY_STRIKE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ARTILLERY_STRIKE

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.CSReserveSelectEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "RESERVE_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FITTING_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ARTEFACT_SLOTS", 
    "BATTLE_ABILITY", 
    "BOOSTER", 
    "CHASSIS_FITTING_ITEM_RENDERER", 
    "CREW_BOOKS", 
    "CUSTOMIZATION", 
    "ENGINE_FITTING_BIG_ITEM_RENDERER", 
    "ENGINE_FITTING_ITEM_RENDERER", 
    "EQUIPMENT", 
    "FITTING_RENDERERS", 
    "GUN_TURRET_FITTING_ITEM_RENDERER", 
    "HANGAR_POPOVER_TOP_MARGIN", 
    "ITEM_TARGETS", 
    "LARGE_POPOVER_WIDTH", 
    "MANDATORY_SLOTS", 
    "MANDATORY_SLOTS_OVERRIDES", 
    "MEDUIM_POPOVER_WIDTH", 
    "MODULE", 
    "MODULE_FITTING_RENDERER_DATA_CLASS_NAME", 
    "OPTIONAL_DEVICE", 
    "ORDER", 
    "RADIO_FITTING_ITEM_RENDERER", 
    "RESERVES_SLOTS", 
    "RESERVE_FITTING_ITEM_RENDERER", 
    "RESERVE_PARAMS_ITEM_RENDERER", 
    "RESERVE_POPOVER_WIDTH", 
    "RESERVE_SLOT1", 
    "RESERVE_SLOT2", 
    "RESERVE_SLOT3", 
    "SHELL", 
    "SHORT_POPOVER_WIDTH", 
    "STORE_SLOTS", 
    "TARGET_HANGAR", 
    "TARGET_HANGAR_CANT_INSTALL", 
    "TARGET_HANGAR_DUPLICATE", 
    "TARGET_OTHER", 
    "TARGET_VEHICLE", 
    "VEHICLE", 
    "VEHICLE_CHASSIS", 
    "VEHICLE_CHASSIS_OVERRIDE", 
    "VEHICLE_DUAL_GUN", 
    "VEHICLE_ENGINE", 
    "VEHICLE_GUN", 
    "VEHICLE_GUN_OVERRIDE", 
    "VEHICLE_RADIO", 
    "VEHICLE_TURRET", 
    "VEHICLE_WHEELED_CHASSIS", 
    "VEHPREVIEW_POPOVER_MIN_AVAILABLE_HEIGHT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "as_updateS", 
    "buyVehicleModule", 
    "listOverlayClosed", 
    "onManageBattleAbilitiesClicked", 
    "setAutoRearm", 
    "setCurrentTab", 
    "setVehicleModule", 
    "showModuleInfo", 
    "upgradeVehicleModule"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.as_updateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.buyVehicleModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.listOverlayClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.onManageBattleAbilitiesClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.setAutoRearm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, autoRearm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.setCurrentTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.setVehicleModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newId, oldId, isRemove)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.showModuleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.upgradeVehicleModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_FortReserveSelectPopover__buildList", 
    "_FortReserveSelectPopover__buildModuleData", 
    "_FortReserveSelectPopover__buildReserveParams", 
    "_FortReserveSelectPopover__getReserveGroup", 
    "_FortReserveSelectPopover__itemsCache", 
    "_populate", 
    "setCurrentTab", 
    "setVehicleModule"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover._FortReserveSelectPopover__buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover._FortReserveSelectPopover__buildModuleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedIdxs, reserve, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover._FortReserveSelectPopover__buildReserveParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover._FortReserveSelectPopover__getReserveGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover.setCurrentTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover.setVehicleModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newId, oldId, isRemove)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.INSPIRATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

INSPIRATION

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener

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

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitCurfewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitExtraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extra)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerBecomeCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerEnterOrLeaveArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerNoLongerCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerOnlineStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerProfileVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerRolesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo, pPermissions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerVehDictChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitRejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitSearchFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, opCode, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitSizeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vInfos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener"
}

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.R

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

### gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover._logger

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

## Relationships

- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover - **INHERITS** -> gui.Scaleform.daapi.view.meta.FittingSelectPopoverMeta.FittingSelectPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover._FortReserveSelectPopover__getReserveGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover._FortReserveSelectPopover__buildModuleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover._FortReserveSelectPopover__buildReserveParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover.setVehicleModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover.setCurrentTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FortReserveSelectPopover._FortReserveSelectPopover__buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.rally.vo_converters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.CSReserveSelectEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitIntroListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitVehiclesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerNoLongerCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerEnterOrLeaveArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitSearchFlagsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitSizeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitMembersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerRolesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerBecomeCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitRosterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitRejoin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitCurfewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitExtraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitErrorReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitFlagsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IUnitListener.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.as_updateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.buyVehicleModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.listOverlayClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.showModuleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.upgradeVehicleModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.setVehicleModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.setCurrentTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.onManageBattleAbilitiesClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FittingSelectPopoverMeta.setAutoRearm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.FITTING_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover - **IMPORTS** -> gui.shared.items_parameters.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover - **IMPORTS** -> gui.shared.items_parameters.params_helper (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.fortifications.FortReserveSelectPopover.IItemsCache.onDisconnected (Runtime class dictionary)