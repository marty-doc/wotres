# gui.impl.lobby.crew.tank_change_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.tank_change_view
- **Objects:** 187
- **Updated:** 2026-12-02 11:11:32

## Objects

### gui.impl.lobby.crew.tank_change_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/tank_change_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "BaseCrewView", 
    "FilterPanelType", 
    "FilterPanelWidget", 
    "FilterState", 
    "GRADE_PREMIUM", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "IPlatoonController", 
    "IRestoreController", 
    "MAX_ROLE_LEVEL", 
    "NO_SLOT", 
    "NO_TANKMAN", 
    "R", 
    "SEARCH_MAX_LENGTH", 
    "SOUNDS", 
    "SoundGroups", 
    "TankChangeVehicleModel", 
    "TankChangeView", 
    "TankChangeViewModel", 
    "VEHICLE_TAGS_FILTER", 
    "VehiclesDataProvider", 
    "ViewFlags", 
    "ViewSettings", 
    "args2params", 
    "backport", 
    "createBackportTooltipDecorator", 
    "dependency", 
    "dialogs", 
    "fillVehicleModel", 
    "getVehicleGradeSettings", 
    "getVehicleLocationSettings", 
    "getVehicleTierSettings", 
    "getVehicleTypeSettings", 
    "showChangeCrewMember"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.BaseCrewView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_onLoading", 
    "_setBackButtonLabel", 
    "_updateViewModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.BaseCrewView._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.BaseCrewView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.BaseCrewView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.BaseCrewView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.BaseCrewView._setBackButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.BaseCrewView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.BaseCrewView._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.BaseCrewView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.FilterPanelType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BARRACKS", 
    "DEFAULT", 
    "MEMBERCHANGE", 
    "PERSONALDATA", 
    "TANKCHANGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelType"
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_FilterPanelWidget__amountInfo", 
    "_FilterPanelWidget__fillModel", 
    "_FilterPanelWidget__hasDiscountAlert", 
    "_FilterPanelWidget__isSearchEnabled", 
    "_FilterPanelWidget__mainFilterSettings", 
    "_FilterPanelWidget__onPopoverStateUpdated", 
    "_FilterPanelWidget__onPopoverStatusChanged", 
    "_FilterPanelWidget__onResetFilter", 
    "_FilterPanelWidget__onSearch", 
    "_FilterPanelWidget__onUpdateFilter", 
    "_FilterPanelWidget__panelType", 
    "_FilterPanelWidget__popoverGroupSettings", 
    "_FilterPanelWidget__popoverTitle", 
    "_FilterPanelWidget__popoverTooltipBody", 
    "_FilterPanelWidget__popoverTooltipHeader", 
    "_FilterPanelWidget__popoverView", 
    "_FilterPanelWidget__searchPlaceholder", 
    "_FilterPanelWidget__searchString", 
    "_FilterPanelWidget__searchTooltipBody", 
    "_FilterPanelWidget__searchTooltipHeader", 
    "_FilterPanelWidget__showResetBtn", 
    "_FilterPanelWidget__state", 
    "_FilterPanelWidget__title", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "applyStateToModel", 
    "createPopOver", 
    "hasAppliedFilters", 
    "onPopoverTooltipCreated", 
    "refreshAmountInfo", 
    "resetState", 
    "updateAmountInfo", 
    "updateFilterToggleCounter", 
    "updateHasDiscountAlert", 
    "updatePopoverGroupSettings", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.LAYOUT_ID

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__fillModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__onPopoverStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__onPopoverStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__onResetFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__onSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__onUpdateFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.applyStateToModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.hasAppliedFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.refreshAmountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.resetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.updateAmountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filteredAmount, totalAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.updateFilterToggleCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterId, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.updateHasDiscountAlert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasDiscountAlert)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.updatePopoverGroupSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, popoverGroupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterPanelWidget"
}

### gui.impl.lobby.crew.tank_change_view.FilterState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "GROUPS", 
    "_clear", 
    "_reinitState", 
    "clear", 
    "reinit", 
    "searchString", 
    "state", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.FilterState.GROUPS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.FilterState._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.FilterState._reinitState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.FilterState.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.FilterState.reinit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.FilterState.searchString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.FilterState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.FilterState.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID, fieldID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.FilterState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.GRADE_PREMIUM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

premium

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.crew.tank_change_view.GUI_ITEM_TYPE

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IItemsCache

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IItemsCache"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Detection and Visibility, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Vehicles, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IPlatoonController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.IRestoreController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDismissedTankmen", 
    "getMaxTankmenBufferLength", 
    "getTankmenBeingDeleted", 
    "getTankmenDeletedBySelling", 
    "onRestoreChangeNotify", 
    "onTankmenBufferUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.crew.tank_change_view.IRestoreController.getDismissedTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IRestoreController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.crew.tank_change_view.IRestoreController.getMaxTankmenBufferLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IRestoreController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.crew.tank_change_view.IRestoreController.getTankmenBeingDeleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IRestoreController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.crew.tank_change_view.IRestoreController.getTankmenDeletedBySelling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.IRestoreController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.crew.tank_change_view.MAX_ROLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.NO_SLOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.NO_TANKMAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.R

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

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tank_change_view.SEARCH_MAX_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.SOUNDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "CONVERSION_AWARD", 
    "CREW_BOOKS_ENTRANCE", 
    "CREW_CHANGE_ROLE", 
    "CREW_LEARN_CLICK", 
    "CREW_PERK_UPGRADE", 
    "CREW_RESET_PERK_HUGE_LOSS", 
    "CREW_RESET_PERK_NO_LOSS", 
    "CREW_RESET_PERK_SELECTION", 
    "CREW_RESET_PERK_XP_LOSS", 
    "CREW_TANK_CLICK", 
    "CREW_TIPS_ERROR", 
    "CREW_TIPS_NOTIFICATION", 
    "MENTORING_LICENSE_AWARD", 
    "OVERLAY_HANGAR_GENERAL", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "OVERLAY_SOUND_SPACE", 
    "STATE_PLACE", 
    "STATE_PLACE_BARRAKS", 
    "STATE_PLACE_HANGAR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getIsElite", 
    "getIsInInventory", 
    "getIsSelected", 
    "getIsTrainingAvailable", 
    "getIsWotPlusVehicle", 
    "setIsElite", 
    "setIsInInventory", 
    "setIsSelected", 
    "setIsTrainingAvailable", 
    "setIsWotPlusVehicle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.vehicle_model.VehicleModel"
  ]
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.getIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.getIsInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.getIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.getIsTrainingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.getIsWotPlusVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.setIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.setIsInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.setIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.setIsTrainingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.setIsWotPlusVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.TankChangeView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "_TankChangeView__dataProvider", 
    "_TankChangeView__fillVehicleList", 
    "_TankChangeView__filterState", 
    "_TankChangeView__isValidForTraining", 
    "_TankChangeView__selectedTmanInvID", 
    "_TankChangeView__tankman", 
    "_TankChangeView__updateModelsData", 
    "_TankChangeView__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_clear", 
    "_fillViewModel", 
    "_filterPanelWidget", 
    "_finalize", 
    "_findWidgetSlotNextIdx", 
    "_getCallbacks", 
    "_getEvents", 
    "_onEmptySlotClick", 
    "_onFilterStateUpdated", 
    "_onInventoryUpdate", 
    "_onLoading", 
    "_onMembersUpdate", 
    "_onResetFilters", 
    "_onTankmanSlotAutoSelect", 
    "_onTankmanSlotClick", 
    "_onVehicleSelected", 
    "_onVehicleUpdated", 
    "_setWidgets", 
    "createToolTip", 
    "getFilterTypeVehicle", 
    "getTooltipData", 
    "itemsCache", 
    "platoonCtrl", 
    "restore", 
    "selectedTmanInvID", 
    "tankman", 
    "vehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.base_crew_view.BaseCrewView"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeView._TankChangeView__fillVehicleList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.TankChangeView._TankChangeView__isValidForTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeView._TankChangeView__updateModelsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeView._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeView._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeView._findWidgetSlotNextIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIDX)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.tank_change_view.TankChangeView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeView._onEmptySlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeView._onFilterStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeView._onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeView._onMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeView._onResetFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeView._onTankmanSlotAutoSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeView._onTankmanSlotClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeView._onVehicleSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.TankChangeView._onVehicleUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.TankChangeView._setWidgets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

### gui.impl.lobby.crew.tank_change_view.TankChangeView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeView.getFilterTypeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.TankChangeView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeView.selectedTmanInvID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeView.tankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeView.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.TankChangeView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getNation", 
    "getVehicleList", 
    "getVehicleListType", 
    "onResetFilters", 
    "onVehicleSelected", 
    "setNation", 
    "setVehicleList"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.base_crew_view_model.BaseCrewViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeViewModel.getNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeViewModel.getVehicleList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeViewModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.TankChangeViewModel.getVehicleListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeViewModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.TankChangeViewModel.setNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.TankChangeViewModel.setVehicleList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.TankChangeViewModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_getConditionSortCriteria", 
    "_getFilterByVehicleGradeCriteria", 
    "_getFilterByVehicleLocationCriteria", 
    "_getFilterByVehicleTierCriteria", 
    "_getFilterByVehicleTypeCriteria", 
    "_getFiltersList", 
    "_getInitialFilterCriteria", 
    "_getSearchCriteria", 
    "_getSortKeyCriteria", 
    "_itemsGetter", 
    "items", 
    "reinit", 
    "tankman", 
    "updateRoot", 
    "vehicle"
  ], 
  "bases": [
    "gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider"
  ]
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getConditionSortCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getFilterByVehicleGradeCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getFilterByVehicleLocationCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getFilterByVehicleTierCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getFilterByVehicleTypeCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getFiltersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getInitialFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getSearchCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getSortKeyCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._itemsGetter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider.reinit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider.tankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider.updateRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.ViewFlags"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tank_change_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tank_change_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tank_change_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tank_change_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tank_change_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tank_change_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tank_change_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tank_change_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tank_change_view.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tank_change_view.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Python API and Object Model, Vehicles

### gui.impl.lobby.crew.tank_change_view.fillVehicleModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tank_change_view.getVehicleGradeSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (options=, withLocation=False, labelResId=77297, tooltipDynAccessor=ResAccessor(resId=77332, path=R.strings.crew.filter.tooltip.vehicleGrade))

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tank_change_view.getVehicleLocationSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tank_change_view.getVehicleTierSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (labelResId=77294)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tank_change_view.getVehicleTypeSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (labelResId=77290, customTooltipBody=77329)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tank_change_view.showChangeCrewMember

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.crew.tank_change_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.FilterState - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tank_change_view.FilterState.searchString (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterState._clear (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterState._reinitState (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterState.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterState.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterState.update (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterState - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tank_change_view.FilterState.state (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterState.GROUPS (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.BaseCrewView - **INHERITS** -> gui.impl.lobby.crew.base_crew_view.BaseCrewWidgetView (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.BaseCrewView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.BaseCrewView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.BaseCrewView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.BaseCrewView._setBackButtonLabel (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.BaseCrewView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.BaseCrewView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.BaseCrewView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.BaseCrewView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.vehicle_model.VehicleModel (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.setIsWotPlusVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.setIsInInventory (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.getIsInInventory (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.setIsTrainingAvailable (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.getIsWotPlusVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.getIsTrainingAvailable (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.getIsSelected (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.setIsSelected (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.getIsElite (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeVehicleModel.setIsElite (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.tank_change_view.FilterPanelType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.FilterPanelType - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterPanelType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeViewModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.crew.common.base_crew_view_model.BaseCrewViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.TankChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeViewModel.setNation (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeViewModel.getVehicleList (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeViewModel.getNation (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeViewModel.setVehicleList (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeViewModel.getVehicleListType (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.SOUNDS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.crew.tank_change_view - **IMPORTS** -> gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.impl.lobby.crew.tank_change_view.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **INHERITS** -> gui.impl.lobby.crew.base_crew_view.BaseCrewView (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView._setWidgets (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView._onEmptySlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tank_change_view.TankChangeView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView._onVehicleUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tank_change_view.TankChangeView.selectedTmanInvID (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView._TankChangeView__isValidForTraining (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView._onTankmanSlotAutoSelect (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView._TankChangeView__updateModelsData (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView._TankChangeView__fillVehicleList (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView._onResetFilters (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tank_change_view.TankChangeView.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tank_change_view.TankChangeView.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView._clear (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView._onVehicleSelected (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView._onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView._onMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView.getFilterTypeVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView._onTankmanSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView._onFilterStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.TankChangeView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.TankChangeView._findWidgetSlotNextIdx (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider - **INHERITS** -> gui.impl.lobby.crew.filter.data_providers.FilterableItemsDataProvider (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getSortKeyCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getConditionSortCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getFilterByVehicleTypeCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getSearchCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider.updateRoot (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getFilterByVehicleTierCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getFiltersList (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getFilterByVehicleLocationCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider.items (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._itemsGetter (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider._getFilterByVehicleGradeCriteria (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tank_change_view.VehiclesDataProvider.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.refreshAmountInfo (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__onSearch (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__onPopoverStatusChanged (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.updateFilterToggleCounter (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__onUpdateFilter (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.updateHasDiscountAlert (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__onResetFilter (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.updateAmountInfo (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._FilterPanelWidget__onPopoverStateUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterPanelWidget._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.resetState (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.LAYOUT_ID (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.hasAppliedFilters (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.updatePopoverGroupSettings (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.FilterPanelWidget - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.FilterPanelWidget.applyStateToModel (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tank_change_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tank_change_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tank_change_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tank_change_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tank_change_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tank_change_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tank_change_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tank_change_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.tank_change_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IRestoreController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.tank_change_view.IRestoreController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IRestoreController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IRestoreController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.impl.lobby.crew.tank_change_view.IRestoreController - **DECLARES_METHOD** -> gui.impl.lobby.crew.tank_change_view.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)