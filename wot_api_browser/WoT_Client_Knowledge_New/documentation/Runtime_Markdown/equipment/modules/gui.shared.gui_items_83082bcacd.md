# gui.shared.gui_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items
- **Objects:** 84
- **Updated:** 2026-12-02 11:16:31

## Objects

### gui.shared.gui_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "ACTION_ENTITY_ITEM", 
    "AGGREGATE_TO_SINGLE_TYPE_KPI_MAP", 
    "CLAN_LOCK", 
    "CONST_CONTAINER", 
    "CREW_SKILL_TO_KPI_NAME_MAP", 
    "Currency", 
    "EQUIPMENT_TYPES", 
    "GUI_ITEM_ECONOMY_CODE", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_INDICES", 
    "GUI_ITEM_TYPE_NAMES", 
    "IGuiItemsFactory", 
    "ITEM_TYPE_INDICES", 
    "ITEM_TYPE_NAMES", 
    "ItemsCollection", 
    "KPI", 
    "R", 
    "TYPE_CHECKING", 
    "Tankman", 
    "VEHICLE_ATTR_TO_KPI_NAME_MAP", 
    "Vehicle", 
    "_logger", 
    "absolute_import", 
    "artefacts", 
    "backport", 
    "badge", 
    "checkForTags", 
    "collectKpi", 
    "crew_book", 
    "crew_skin", 
    "customization", 
    "data", 
    "dependency", 
    "dossier", 
    "factories", 
    "fitting_item", 
    "formatMoneyError", 
    "getItemIconName", 
    "getItemTypeID", 
    "getKpiFormatDescription", 
    "getKpiValueString", 
    "getNiceNumberFormat", 
    "getTypeOfCompactDescr", 
    "getVehicleComponentsByType", 
    "getVehicleParameterText", 
    "getVehicleSuitablesByType", 
    "gui_item", 
    "gui_item_economics", 
    "isItemVehicleHull", 
    "items_actions", 
    "kpiAddEnding", 
    "kpiFormatNoSignValue", 
    "kpiFormatValue", 
    "kpiFormatValueRange", 
    "logging", 
    "loot_box", 
    "marker_items", 
    "mergeAggregateKpi", 
    "processors", 
    "tankman_skill", 
    "vehicle_adjusters", 
    "vehicle_equipment", 
    "vehicle_helpers", 
    "vehicle_mechanics", 
    "vehicle_modules", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.ACTION_ENTITY_ITEM

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTIONS_SECTION_NAME", 
    "ACTION_NAME_IDX", 
    "ACTION_STEP_IDX", 
    "AFFECTED_ACTIONS_IDX", 
    "ENTITIES_SECTION_NAME", 
    "STEPS_SECTION_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.shared.gui_items.CLAN_LOCK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.shared.gui_items.CONST_CONTAINER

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

**Additional Topics:** User Interface

### gui.shared.gui_items.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.shared.gui_items.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.EQUIPMENT_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "battleAbilities", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "regular", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "battleBoosters", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.EQUIPMENT_TYPES"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CENTER_UNAVAILABLE", 
    "ITEM_IS_DUPLICATED", 
    "ITEM_IS_HIDDEN", 
    "ITEM_NO_PRICE", 
    "NOT_ENOUGH_BPCOIN", 
    "NOT_ENOUGH_CREDITS", 
    "NOT_ENOUGH_CRYSTAL", 
    "NOT_ENOUGH_CURRENCIES", 
    "NOT_ENOUGH_EQUIP_COIN", 
    "NOT_ENOUGH_EVENT_COIN", 
    "NOT_ENOUGH_GOLD", 
    "NOT_ENOUGH_MONEY", 
    "NO_RENT_PRICE", 
    "RENTAL_DISABLED", 
    "RENTAL_TIME_EXCEEDED", 
    "RESTORE_DISABLED", 
    "UNDEFINED", 
    "UNLOCK_ERROR", 
    "WALLET_NOT_AVAILABLE", 
    "getCurrencyError", 
    "isCurrencyError"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE.getCurrencyError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE"
}

**Additional Topics:** Progression and Economy, User Interface

### gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE.isCurrencyError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, errCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE"
}

**Additional Topics:** Progression and Economy, User Interface

### gui.shared.gui_items.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface

### gui.shared.gui_items.IGuiItemsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.IGuiItemsFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.IGuiItemsFactory.createAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.IGuiItemsFactory.createBadge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.IGuiItemsFactory.createCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.gui_items.IGuiItemsFactory.createEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.IGuiItemsFactory.createGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.IGuiItemsFactory.createGuiItemFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.IGuiItemsFactory.createGuiItemsOfSameType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.IGuiItemsFactory.createLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBoxID, lootBoxConfig, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.IGuiItemsFactory.createModuleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, itemType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.IGuiItemsFactory.createOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

### gui.shared.gui_items.IGuiItemsFactory.createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.IGuiItemsFactory.createShell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.gui_items.IGuiItemsFactory.createTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.IGuiItemsFactory.createTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.IGuiItemsFactory.createVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, state, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.IGuiItemsFactory.createVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.IGuiItemsFactory.createVehicleChassis

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.IGuiItemsFactory.createVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.IGuiItemsFactory.createVehicleEngine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.IGuiItemsFactory.createVehicleFuelTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.IGuiItemsFactory.createVehicleGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.IGuiItemsFactory.createVehicleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.IGuiItemsFactory.createVehicleRadio

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.IGuiItemsFactory.createVehicleTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.ITEM_TYPE_INDICES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.ItemsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.ItemsCollection.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.ItemsCollection"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.KPI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Name", 
    "Type", 
    "_KPI__isDebuff", 
    "_KPI__isSituational", 
    "_KPI__name", 
    "_KPI__specValue", 
    "_KPI__type", 
    "_KPI__value", 
    "_KPI__vehicleTypes", 
    "getDescriptionR", 
    "getLongDescriptionR", 
    "isDebuff", 
    "isPositive", 
    "name", 
    "situational", 
    "specValue", 
    "type", 
    "value", 
    "vehicleTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.KPI.Name

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.KPI"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.KPI.Type

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.KPI"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.KPI.getDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.KPI"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.KPI.getLongDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.KPI"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.KPI.isDebuff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.KPI"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.KPI.isPositive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.KPI"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.KPI.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.KPI"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.KPI.situational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.KPI"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.KPI.specValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.KPI"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.KPI.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.KPI"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.KPI.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.KPI"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.KPI.vehicleTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.KPI"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.shared.gui_items.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### gui.shared.gui_items._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.gui_items.checkForTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vTags, tags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.collectKpi

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.formatMoneyError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currency)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.getItemIconName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.getItemTypeID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.getKpiFormatDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (kpi)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.getKpiValueString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.getNiceNumberFormat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.getTypeOfCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.getVehicleComponentsByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, itemTypeIdx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.shared.gui_items.getVehicleParameterText

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.gui_items.getVehicleSuitablesByType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.isItemVehicleHull

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.kpiAddEnding

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (kpiName, text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.kpiFormatNoSignValue

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.kpiFormatValue

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.kpiFormatValueRange

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.mergeAggregateKpi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (aggregateKpi)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.badge (Runtime module namespace reference)
- gui.shared.gui_items.ItemsCollection - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.gui_items.ItemsCollection - **DECLARES_METHOD** -> gui.shared.gui_items.ItemsCollection.filter (Runtime class dictionary)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.crew_skin (Runtime module namespace reference)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.crew_book (Runtime module namespace reference)
- gui.shared.gui_items - **EXPOSES_RUNTIME_INSTANCE** -> items.EQUIPMENT_TYPES (Instance found in module global namespace)
- gui.shared.gui_items - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.customization (Runtime module namespace reference)
- gui.shared.gui_items.KPI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.KPI - **DECLARES_PROPERTY** -> gui.shared.gui_items.KPI.name (Runtime property descriptor)
- gui.shared.gui_items.KPI - **DECLARES_PROPERTY** -> gui.shared.gui_items.KPI.vehicleTypes (Runtime property descriptor)
- gui.shared.gui_items.KPI - **DECLARES_PROPERTY** -> gui.shared.gui_items.KPI.type (Runtime property descriptor)
- gui.shared.gui_items.KPI - **DECLARES_METHOD** -> gui.shared.gui_items.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.shared.gui_items.KPI - **DECLARES_PROPERTY** -> gui.shared.gui_items.KPI.value (Runtime property descriptor)
- gui.shared.gui_items.KPI - **DECLARES_PROPERTY** -> gui.shared.gui_items.KPI.specValue (Runtime property descriptor)
- gui.shared.gui_items.KPI - **DECLARES_PROPERTY** -> gui.shared.gui_items.KPI.isDebuff (Runtime property descriptor)
- gui.shared.gui_items.KPI - **DECLARES_PROPERTY** -> gui.shared.gui_items.KPI.isPositive (Runtime property descriptor)
- gui.shared.gui_items.KPI - **DECLARES_PROPERTY** -> gui.shared.gui_items.KPI.situational (Runtime property descriptor)
- gui.shared.gui_items.KPI - **DECLARES_METHOD** -> gui.shared.gui_items.KPI.getDescriptionR (Runtime class dictionary)
- gui.shared.gui_items.KPI - **DECLARES_METHOD** -> gui.shared.gui_items.KPI.Type (Runtime class dictionary)
- gui.shared.gui_items.KPI - **DECLARES_METHOD** -> gui.shared.gui_items.KPI.Name (Runtime class dictionary)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.Tankman (Runtime module namespace reference)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.loot_box (Runtime module namespace reference)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.vehicle_helpers (Runtime module namespace reference)
- gui.shared.gui_items - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.gui_item_economics (Runtime module namespace reference)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.tankman_skill (Runtime module namespace reference)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.vehicle_equipment (Runtime module namespace reference)
- gui.shared.gui_items - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.marker_items (Runtime module namespace reference)
- gui.shared.gui_items.ACTION_ENTITY_ITEM - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.vehicle_modules (Runtime module namespace reference)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.vehicle_mechanics (Runtime module namespace reference)
- gui.shared.gui_items - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.Vehicle (Runtime module namespace reference)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.factories (Runtime module namespace reference)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.data (Runtime module namespace reference)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.artefacts (Runtime module namespace reference)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.processors (Runtime module namespace reference)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.fitting_item (Runtime module namespace reference)
- gui.shared.gui_items - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.shared.gui_items.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.gui_items.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.gui_items.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.gui_items.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.gui_items.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.gui_items.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.gui_items.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.dossier (Runtime module namespace reference)
- gui.shared.gui_items.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.gui_item (Runtime module namespace reference)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.items_actions (Runtime module namespace reference)
- gui.shared.gui_items.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items - **IMPORTS** -> gui.shared.gui_items.vehicle_adjusters (Runtime module namespace reference)
- gui.shared.gui_items.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.shared.gui_items.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)