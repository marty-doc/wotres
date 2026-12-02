# gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab
- **Objects:** 85
- **Updated:** 2026-12-02 11:02:01

## Objects

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/restore_vehicles_tab.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "CACHE_SYNC_REASON", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "DialogsInterface", 
    "GUI_ITEM_TYPE", 
    "IRestoreController", 
    "ItemPrice", 
    "R", 
    "REQ_CRITERIA", 
    "RestoreExchangeCreditsMeta", 
    "RestoreVehiclesTabView", 
    "RestoreVehiclesTabViewMeta", 
    "StorageCarouselDataProvider", 
    "StorageCarouselFilter", 
    "_RestoreStorageCarouselFilter", 
    "_RestoreVehiclesDataProvider", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "enoughCreditsForRestore", 
    "getItemPricesVO", 
    "getVehicleRestoreInfo", 
    "shared_events"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.CACHE_SYNC_REASON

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.CONTEXT_MENU_HANDLER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController.getDismissedTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController.getMaxTankmenBufferLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController.getTankmenBeingDeleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController.getTankmenDeletedBySelling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_ItemPrice__defPrice", 
    "_ItemPrice__price", 
    "defPrice", 
    "getActionPrc", 
    "getActionPrcAsMoney", 
    "getCurrency", 
    "isActionPrice", 
    "isDefined", 
    "price"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.defPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.getActionPrc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.getActionPrcAsMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.isActionPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.R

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreExchangeCreditsMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getSubmitterType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreExchangeCreditsMeta._getSubmitterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreExchangeCreditsMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_RestoreVehiclesTabView__updateVehicles", 
    "_createDataProvider", 
    "_dispose", 
    "_onCacheResync", 
    "_populate", 
    "_restoreCtrl", 
    "restoreItem", 
    "showItemInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.RestoreVehiclesTabViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView._RestoreVehiclesTabView__updateVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView._createDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView._onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView.restoreItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView.showItemInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "restoreItem"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabViewMeta.restoreItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_buildVehicle", 
    "_getVehicleStats", 
    "_setBaseCriteria", 
    "_vehicleComparisonKey"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider._buildVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider._getVehicleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider._setBaseCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider._vehicleComparisonKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "load"
  ], 
  "bases": [
    "gui.filters.carousel_filter.SessionCarouselFilter"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselFilter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreStorageCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "save"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselFilter"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreStorageCarouselFilter.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreStorageCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_addCriteria", 
    "_buildVehicle", 
    "applyFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider._addCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider._buildVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider.applyFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.enoughCreditsForRestore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (restoreCreditsPrice, itemsCache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.getItemPricesVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*itemPrices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.getVehicleRestoreInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreVehiclesDataProvider._addCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreExchangeCreditsMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreExchangeCreditsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreExchangeCreditsMeta._getSubmitterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.vehicle_view.VehicleView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabViewMeta.restoreItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreStorageCarouselFilter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreStorageCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab._RestoreStorageCarouselFilter.save (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.CONTEXT_MENU_HANDLER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselFilter - **INHERITS** -> gui.filters.carousel_filter.SessionCarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselFilter.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.price (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.defPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView - **INHERITS** -> gui.Scaleform.daapi.view.meta.RestoreVehiclesTabViewMeta.RestoreVehiclesTabViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView.showItemInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView._onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView._createDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView.restoreItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.RestoreVehiclesTabView._RestoreVehiclesTabView__updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider._getVehicleStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider._setBaseCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.StorageCarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)