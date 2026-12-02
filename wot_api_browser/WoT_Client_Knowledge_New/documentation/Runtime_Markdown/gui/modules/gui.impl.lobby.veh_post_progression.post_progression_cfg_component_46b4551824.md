# gui.impl.lobby.veh_post_progression.post_progression_cfg_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.veh_post_progression.post_progression_cfg_component
- **Objects:** 143
- **Updated:** 2026-12-02 11:14:00

## Objects

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/veh_post_progression/post_progression_cfg_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "ACTION_TYPES", 
    "BigWorld", 
    "CACHE_SYNC_REASON", 
    "CfgPairModificationTooltipView", 
    "CfgProgressionLevelTooltipView", 
    "EXT_MONEY_UNDEFINED", 
    "Event", 
    "ExtendedCurrency", 
    "ExtendedMoney", 
    "GROUP_ID_BY_FEATURE", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "IWalletController", 
    "ModificationModel", 
    "PostProgressionAvailability", 
    "PostProgressionBaseComponentView", 
    "PostProgressionCfgComponentView", 
    "PostProgressionCfgViewModel", 
    "PostProgressionCompletion", 
    "PostProgressionStepState", 
    "PriceItemModel", 
    "ProgressionAvailability", 
    "ProgressionState", 
    "PurchaseCheckResult", 
    "PurchaseProvider", 
    "R", 
    "RoleSlotTooltipView", 
    "SetupTooltipView", 
    "StepState", 
    "_AVAILABILITY_MAP", 
    "_COMPLETION_MAP", 
    "_STEP_STATE_MAP", 
    "_TOGGLING_COOLDOWN", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "factory", 
    "g_clientUpdateManager", 
    "iteritems", 
    "storeLastSeenStep", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ACTION_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgPairModificationTooltipView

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
    "_itemsCache", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgPairModificationTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, stepID, modificationId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgPairModificationTooltipView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgPairModificationTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgPairModificationTooltipView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgProgressionLevelTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsUnlocked", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CmpProgressionLevelTooltipView"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgProgressionLevelTooltipView._getIsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, step)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgProgressionLevelTooltipView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgProgressionLevelTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgProgressionLevelTooltipView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.EXT_MONEY_UNDEFINED

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.Event"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedCurrency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BY_WEIGHT", 
    "FREE_XP", 
    "VEH_XP", 
    "XP"
  ], 
  "bases": [
    "gui.shared.money.Currency"
  ]
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "freeXP", 
    "isXPCompound", 
    "toMoneyTuple", 
    "vehXP", 
    "xp"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney.isXPCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney.vehXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.GUI_ITEM_TYPE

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getPriceType", 
    "getRoleCategory", 
    "price", 
    "setRoleCategory"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.base_modification_model.BaseModificationModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel.getPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel.getRoleCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel.setRoleCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionAvailability

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AVAILABLE", 
    "NOT_EXISTS", 
    "VEH_IN_BATTLE", 
    "VEH_IN_BREAKER", 
    "VEH_IN_FORMATION", 
    "VEH_IN_QUEUE", 
    "VEH_IS_BROKEN", 
    "VEH_IS_RENTED", 
    "VEH_IS_RENT_OVER", 
    "VEH_NOT_ELITE", 
    "VEH_NOT_IN_INVENTORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionAvailability._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionAvailability"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_PostProgressionBaseComponentView__fillChildrenArray", 
    "_PostProgressionBaseComponentView__fillGridModel", 
    "_PostProgressionBaseComponentView__fillModificationsArray", 
    "_PostProgressionBaseComponentView__fillRestrictionsModel", 
    "_PostProgressionBaseComponentView__onMainStepSelectClick", 
    "_PostProgressionBaseComponentView__onMultiStepSelectClick", 
    "_PostProgressionBaseComponentView__onViewRendered", 
    "_PostProgressionBaseComponentView__updateSelection", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_eventManager", 
    "_fillBonusesArray", 
    "_fillControlsModel", 
    "_fillModification", 
    "_fillMultiStepModel", 
    "_fillPersistentBonuses", 
    "_fillSingleStepModel", 
    "_finalize", 
    "_initialize", 
    "_notifyCustomState", 
    "_onLoading", 
    "_onMainStepActionClick", 
    "_onMultiStepActionClick", 
    "_parseTooltipEvent", 
    "_removeListeners", 
    "_selectionProvider", 
    "_updateAll", 
    "_updateVehicle", 
    "_updateViewModel", 
    "_vehicle", 
    "onCustomProgressionState", 
    "onViewRendered", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillChildrenArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, childrenArray, childrenIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillGridModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, grid, postProgression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillModificationsArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modsArray, modifications)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillRestrictionsModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, restrictionsModel, restrictions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMainStepSelectClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMultiStepSelectClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onViewRendered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__updateSelection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillBonusesArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusesArray, kpiList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillControlsModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, postProgression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modModel, modification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillMultiStepModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepModel, step, selectedModID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillPersistentBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses, postProgression, completion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillSingleStepModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepModel, step)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._notifyCustomState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._onMainStepActionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._onMultiStepActionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._parseTooltipEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._updateAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, availabilityReason, completion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "_PostProgressionCfgComponentView__balance", 
    "_PostProgressionCfgComponentView__cancelLockToggling", 
    "_PostProgressionCfgComponentView__creditsRate", 
    "_PostProgressionCfgComponentView__fillPriceModel", 
    "_PostProgressionCfgComponentView__getStepsToPurchase", 
    "_PostProgressionCfgComponentView__getUnlockedMainSteps", 
    "_PostProgressionCfgComponentView__intCD", 
    "_PostProgressionCfgComponentView__itemsCache", 
    "_PostProgressionCfgComponentView__lockToggling", 
    "_PostProgressionCfgComponentView__lockTogglingCallbackID", 
    "_PostProgressionCfgComponentView__onGoBackAction", 
    "_PostProgressionCfgComponentView__onPurchaseClick", 
    "_PostProgressionCfgComponentView__onResearchAction", 
    "_PostProgressionCfgComponentView__onSyncCompleted", 
    "_PostProgressionCfgComponentView__togglingSteps", 
    "_PostProgressionCfgComponentView__unlockToggling", 
    "_PostProgressionCfgComponentView__updateLastSeenModification", 
    "_PostProgressionCfgComponentView__updateMoney", 
    "_PostProgressionCfgComponentView__updateTogglingLock", 
    "_PostProgressionCfgComponentView__walletController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_fillControlsModel", 
    "_fillModification", 
    "_fillMultiStepModel", 
    "_fillPersistentBonuses", 
    "_fillSingleStepModel", 
    "_finalize", 
    "_onLoading", 
    "_onMainStepActionClick", 
    "_onMultiStepActionClick", 
    "_onPrebattleSwitchToggleClick", 
    "_removeListeners", 
    "_updateAll", 
    "_updateVehicle", 
    "_updateViewModel", 
    "createToolTipContent", 
    "invalidateVehicle", 
    "onGoBackAction", 
    "onResearchAction", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__cancelLockToggling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__fillPriceModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, priceModel, price, checkResult)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__getStepsToPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__getUnlockedMainSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__lockToggling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__onGoBackAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__onPurchaseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__onResearchAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

**Additional Topics:** Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__unlockToggling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__updateLastSeenModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__updateMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__updateTogglingLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLocked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._fillControlsModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, postProgression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._fillModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modModel, modification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._fillMultiStepModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepModel, step, selectedModID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._fillPersistentBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses, postProgression, completion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._fillSingleStepModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepModel, step)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._onMainStepActionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._onMultiStepActionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._onPrebattleSwitchToggleClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._updateAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, availabilityReason, completion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView.invalidateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getPurchasePreviewType", 
    "onGoBackAction", 
    "onResearchAction", 
    "purchasePreview"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel.getPurchasePreviewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel.purchasePreview

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCompletion

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EMPTY", 
    "FULL", 
    "PARTIAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCompletion._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCompletion"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionStepState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "LOCKED", 
    "RECEIVED", 
    "RESTRICTED", 
    "UNLOCKED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionStepState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionStepState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIsEnough", 
    "getName", 
    "getValue", 
    "setIsEnough", 
    "setName", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.getIsEnough

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.setIsEnough

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ProgressionAvailability

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AVAILABLE", 
    "UNAVAILABLEBATTLE", 
    "UNAVAILABLEBREAKER", 
    "UNAVAILABLEBROKEN", 
    "UNAVAILABLEELITE", 
    "UNAVAILABLEFORMATION", 
    "UNAVAILABLEPURCHASE", 
    "UNAVAILABLERENT", 
    "UNAVAILABLERENTOVER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ProgressionAvailability._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ProgressionAvailability"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ProgressionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FINAL", 
    "INITIAL", 
    "TRANSITIONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ProgressionState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ProgressionState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseCheckResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.veh_post_progression.models.purchase.PurchaseCheckResult"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EXCHANGE_PROCESSORS", 
    "_PurchaseProvider__wallet", 
    "isEnoughMoney", 
    "mayConsume", 
    "mayConsumeWithExhange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider.isEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, balance, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider.mayConsume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, balance, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider.mayConsumeWithExhange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, balance, price, creditsRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.R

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

**Additional Topics:** XML and Game Configuration, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_RoleSlotTooltipView__fillRole", 
    "_RoleSlotTooltipView__fillRolesData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.base_feature_tooltip_view.BaseFeatureTooltipView"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView._RoleSlotTooltipView__fillRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleModel, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView._RoleSlotTooltipView__fillRolesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, step, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.SetupTooltipView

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
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.base_feature_tooltip_view.BaseFeatureTooltipView"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.SetupTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, step, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.SetupTooltipView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.SetupTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.SetupTooltipView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.StepState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AVAILABLEPURCHASE", 
    "RECEIVED", 
    "RESTRICTED", 
    "UNAVAILABLELOCKED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.StepState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cfg_component.StepState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component._TOGGLING_COOLDOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_cfg_component.storeLastSeenStep

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleIntCD, stepID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Store and Purchases

## Relationships

- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.post_progression.base_modification_model.BaseModificationModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel.getRoleCategory (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel.price (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel.setRoleCategory (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ModificationModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ProgressionState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ProgressionState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ProgressionState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView - **INHERITS** -> gui.impl.lobby.veh_post_progression.tooltips.base_feature_tooltip_view.BaseFeatureTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView._RoleSlotTooltipView__fillRolesData (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.RoleSlotTooltipView._RoleSlotTooltipView__fillRole (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgPairModificationTooltipView - **INHERITS** -> gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgPairModificationTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgPairModificationTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgPairModificationTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgPairModificationTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionAvailability - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionAvailability - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionAvailability._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider.mayConsumeWithExhange (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider.mayConsume (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseProvider.isEnoughMoney (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionStepState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionStepState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionStepState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **INHERITS** -> gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._fillModification (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__onGoBackAction (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._fillPersistentBonuses (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView.invalidateVehicle (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._fillControlsModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._fillMultiStepModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._fillSingleStepModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__updateTogglingLock (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__updateMoney (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._onMainStepActionClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__getStepsToPurchase (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._finalize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._updateAll (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__onResearchAction (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__cancelLockToggling (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__getUnlockedMainSteps (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._addListeners (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__updateLastSeenModification (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._onMultiStepActionClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._onPrebattleSwitchToggleClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._updateVehicle (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__onPurchaseClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__unlockToggling (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgComponentView._PostProgressionCfgComponentView__lockToggling (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedCurrency - **INHERITS** -> gui.shared.money.Currency (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.setValue (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.setName (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.setIsEnough (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.getName (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.getValue (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel.getIsEnough (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PriceItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PurchaseCheckResult - **INHERITS** -> gui.veh_post_progression.models.purchase.PurchaseCheckResult (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney - **INHERITS** -> gui.shared.money.Money (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney.isXPCompound (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney.freeXP (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney.toMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney.vehXP (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ExtendedMoney.xp (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMainStepSelectClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._finalize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillModification (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillMultiStepModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillRestrictionsModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillModificationsArray (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._addListeners (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillPersistentBonuses (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillGridModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillChildrenArray (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._onMultiStepActionClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__updateSelection (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._parseTooltipEvent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._notifyCustomState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillControlsModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._updateAll (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillSingleStepModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onViewRendered (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._onMainStepActionClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._updateVehicle (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMultiStepSelectClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionBaseComponentView._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel.purchasePreview (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel.getPurchasePreviewType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCfgViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgProgressionLevelTooltipView - **INHERITS** -> gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.CmpProgressionLevelTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgProgressionLevelTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgProgressionLevelTooltipView._getIsUnlocked (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgProgressionLevelTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.CfgProgressionLevelTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.SetupTooltipView - **INHERITS** -> gui.impl.lobby.veh_post_progression.tooltips.base_feature_tooltip_view.BaseFeatureTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.SetupTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.SetupTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.SetupTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.SetupTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.StepState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.StepState - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.StepState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component - **EXPOSES_RUNTIME_INSTANCE** -> gui.veh_post_progression.models.ext_money.ExtendedMoney (Instance found in module global namespace)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ProgressionAvailability - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ProgressionAvailability - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.ProgressionAvailability._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCompletion - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCompletion - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.PostProgressionCompletion._member_type_ (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cfg_component.Event - **DECLARES_METHOD** -> gui.impl.lobby.veh_post_progression.post_progression_cfg_component.Event.clear (Runtime class dictionary)