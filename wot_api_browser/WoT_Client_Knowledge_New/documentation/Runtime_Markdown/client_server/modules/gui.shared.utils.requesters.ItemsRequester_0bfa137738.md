# gui.shared.utils.requesters.ItemsRequester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.ItemsRequester
- **Objects:** 350
- **Updated:** 2026-12-02 11:17:27

## Objects

### gui.shared.utils.requesters.ItemsRequester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/ItemsRequester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 89, 
  "attribute_names": [
    "BADGES_BLOCK", 
    "BATTLE_PASS_PDATA_KEY", 
    "BigWorld", 
    "CompoundPredicateCondition", 
    "CrewSkinType", 
    "CustomizationDisplayType", 
    "CustomizationInvData", 
    "DO_LOG_BROKEN_SYNC", 
    "GOODIE_STATE", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "GuiItemsCacheInvalidatorParams", 
    "IGuiItemsFactory", 
    "IItemsCache", 
    "IItemsRequester", 
    "ITEM_PRICE_EMPTY", 
    "IVehiclePostProgressionController", 
    "IntCDProtectionRequestCriteria", 
    "IntCDProtector", 
    "InventoryPredicateCondition", 
    "ItemsCollection", 
    "ItemsRequester", 
    "LOG_DEBUG", 
    "LOG_NOTE", 
    "LOG_WARNING", 
    "LayoutIterator", 
    "Milestones", 
    "NegativeCompoundPredicateCondition", 
    "OrCompoundPredicateCondition", 
    "PredicateCondition", 
    "REQ_CRITERIA", 
    "RESEARCH_CRITERIA", 
    "RequestCriteria", 
    "SeasonType", 
    "SelectDistinctFilter", 
    "SkinInvData", 
    "TYPE_CHECKING", 
    "TankmenStatsCache", 
    "VEHICLE_TAGS", 
    "VehicleCanInstallC11nCriteria", 
    "VehsMultiNationSuitableCriteria", 
    "VehsSuitableCriteria", 
    "_CriteriaCondition", 
    "_hasSuitableC11n", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "checkForTags", 
    "collectGuiItemsCacheInvalidators", 
    "constants", 
    "defaultdict", 
    "dependency", 
    "distributeLoopOverTicks", 
    "dossiers2", 
    "g_playerEvents", 
    "getDiffID", 
    "getTypeOfCompactDescr", 
    "getVehicleSuitablesByType", 
    "isMainInNationGroupSafe", 
    "isPlayerAvatar", 
    "iterVehTypeCDsInNationGroup", 
    "iterVehiclesWithNationGroupInOrder", 
    "iteritems", 
    "itervalues", 
    "lfilter", 
    "listvalues", 
    "logging", 
    "makeIntCompactDescrByID", 
    "namedtuple", 
    "nations", 
    "operator", 
    "range", 
    "synchronizeDicts", 
    "tankmen", 
    "unicode", 
    "vehicle_items_getter", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "wg_async", 
    "wg_await", 
    "zip"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.BATTLE_PASS_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battlePass

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.CompoundPredicateCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "lookInInventory"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.PredicateCondition"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.CompoundPredicateCondition.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.CompoundPredicateCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.CrewSkinType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CREW_SKIN", 
    "ITEM_GROUP", 
    "RANGE"
  ], 
  "bases": []
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.CustomizationDisplayType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FANTASTICAL", 
    "HISTORICAL", 
    "NON_HISTORICAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.requesters.ItemsRequester.CustomizationInvData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "DRESSED", 
    "ITEMS", 
    "NOVELTY_DATA", 
    "OUTFITS", 
    "OUTFITS_POOL", 
    "PROGRESSION", 
    "SERIAL_NUMBERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.requesters.ItemsRequester.DO_LOG_BROKEN_SYNC

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.GOODIE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE", 
    "USED"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GuiItemsCacheInvalidatorParams(inventory, invalidate, diff)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "diff", 
    "invalidate", 
    "inventory"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GuiItemsCacheInvalidatorParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GuiItemsCacheInvalidatorParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams.diff

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams.invalidate

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams.inventory

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createBadge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createGuiItemFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createGuiItemsOfSameType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBoxID, lootBoxConfig, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createModuleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, itemType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createShell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, state, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleChassis

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleEngine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleFuelTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleRadio

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Turrets and Guns

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "achievements20", 
    "anonymizer", 
    "badges", 
    "battlePass", 
    "battleRoyale", 
    "blueprints", 
    "challenges", 
    "doesVehicleExist", 
    "dossiers", 
    "epicMetaGame", 
    "festivity", 
    "freeTankmenBerthsCount", 
    "gameRestrictions", 
    "getAccountDossier", 
    "getBadgeByID", 
    "getBadges", 
    "getBattleRoyaleStats", 
    "getClanInfo", 
    "getCrewSkin", 
    "getDismissedTankmen", 
    "getDogTag", 
    "getInventoryTankmen", 
    "getInventoryTankmenRO", 
    "getItem", 
    "getItemByCD", 
    "getItems", 
    "getItemsAsync", 
    "getLayout", 
    "getLayoutState", 
    "getLayoutsVehicleCopy", 
    "getPreviousItem", 
    "getReceivedBadges", 
    "getServiceRecordCustomization", 
    "getStockVehicle", 
    "getStyles", 
    "getTankman", 
    "getTankmanDossier", 
    "getTankmen", 
    "getTypedItemsByCDs", 
    "getVehPostProgression", 
    "getVehicle", 
    "getVehicleCopy", 
    "getVehicleCopyByCD", 
    "getVehicleDossier", 
    "getVehicleDossiersIterator", 
    "getVehicles", 
    "getWTR", 
    "giftSystem", 
    "goodies", 
    "hasAnyTmanInBarracks", 
    "invalidateCache", 
    "inventory", 
    "onDisconnected", 
    "petSystem", 
    "ranked", 
    "recycleBin", 
    "removeUnsuitableTankmen", 
    "requestUserDossier", 
    "requestUserVehicleDossier", 
    "sessionStats", 
    "shop", 
    "stats", 
    "tankmenInBarracksCount", 
    "tankmenStatsCache", 
    "tokens", 
    "unloadUserDossier", 
    "vehicleRotation"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.achievements20

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.anonymizer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.badges

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.battlePass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.battleRoyale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.blueprints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.challenges

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.doesVehicleExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.dossiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.epicMetaGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.festivity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.freeTankmenBerthsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.gameRestrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getBadgeByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badgeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getBadges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getBattleRoyaleStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getCrewSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skinID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getDismissedTankmen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getDogTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getInventoryTankmen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getInventoryTankmenRO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, nationID, innationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getItemsAsync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getLayout

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getLayoutState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getLayoutsVehicleCopy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getPreviousItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, invDataIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getReceivedBadges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getServiceRecordCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getStockVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getTankmen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicleCopy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicleCopyByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicleDossiersIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getWTR

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.giftSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.goodies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.hasAnyTmanInBarracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.invalidateCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.inventory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.petSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.ranked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.recycleBin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.removeUnsuitableTankmen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.requestUserDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.requestUserVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID, vehTypeCompDescr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.sessionStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.shop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.stats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.tankmenInBarracksCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.tankmenStatsCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.tokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.unloadUserDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.IItemsRequester.vehicleRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.IItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.IntCDProtectionRequestCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
  ]
}

**Additional Topics:** Armor and Protection, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.InventoryPredicateCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "lookInInventory"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.PredicateCondition"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.InventoryPredicateCondition.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.InventoryPredicateCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsCollection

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsCollection.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsCollection"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 95, 
  "attribute_names": [
    "_AccountItem", 
    "_ItemsRequester__checkFittingItemsSync", 
    "_ItemsRequester__deleteItemFromCache", 
    "_ItemsRequester__getAccountDossierDescr", 
    "_ItemsRequester__getTankmanDossierDescr", 
    "_ItemsRequester__getTankmenIDsForTankman", 
    "_ItemsRequester__getTankmenIDsForVehicle", 
    "_ItemsRequester__getVehicleCDForTankman", 
    "_ItemsRequester__getVehicleDossierDescr", 
    "_ItemsRequester__makeBadge", 
    "_ItemsRequester__makeDismissedTankman", 
    "_ItemsRequester__makeItem", 
    "_ItemsRequester__makeSimpleItem", 
    "_ItemsRequester__makeSimpleItemsByType", 
    "_ItemsRequester__makeTankman", 
    "_ItemsRequester__makeVehicle", 
    "_ItemsRequester__restoreItemCustomState", 
    "_ItemsRequester__vehPostProgressionCtrl", 
    "_invalidateItems", 
    "_invalidateUnlocks", 
    "achievements20", 
    "anonymizer", 
    "badges", 
    "battlePass", 
    "battleRoyale", 
    "blueprints", 
    "challenges", 
    "clear", 
    "doesVehicleExist", 
    "dossiers", 
    "epicMetaGame", 
    "festivity", 
    "fini", 
    "freeTankmenBerthsCount", 
    "gameRestrictions", 
    "getAccountDossier", 
    "getBadgeByID", 
    "getBadges", 
    "getBattleRoyaleStats", 
    "getClanInfo", 
    "getCrewSkin", 
    "getDismissedTankmen", 
    "getDogTag", 
    "getInventoryTankmen", 
    "getInventoryTankmenRO", 
    "getItem", 
    "getItemByCD", 
    "getItems", 
    "getItemsAsync", 
    "getLayout", 
    "getLayoutState", 
    "getLayoutsVehicleCopy", 
    "getPreviousItem", 
    "getReceivedBadges", 
    "getServiceRecordCustomization", 
    "getStockVehicle", 
    "getStyles", 
    "getTankman", 
    "getTankmanDossier", 
    "getTankmen", 
    "getTypedItemsByCDs", 
    "getVehPostProgression", 
    "getVehicle", 
    "getVehicleCopy", 
    "getVehicleCopyByCD", 
    "getVehicleDossier", 
    "getVehicleDossiersIterator", 
    "getVehicles", 
    "getWTR", 
    "giftSystem", 
    "goodies", 
    "hasAnyTmanInBarracks", 
    "invalidateCache", 
    "inventory", 
    "isSynced", 
    "itemsFactory", 
    "onDisconnected", 
    "petSystem", 
    "ranked", 
    "recycleBin", 
    "removeUnsuitableTankmen", 
    "request", 
    "requestUserDossier", 
    "requestUserVehicleDossier", 
    "sessionStats", 
    "shop", 
    "stats", 
    "tankmenInBarracksCount", 
    "tankmenStatsCache", 
    "tokens", 
    "unloadUserDossier", 
    "vehicleRotation"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.IItemsRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._AccountItem

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_AccountItem(dossier, clanInfo, seasons, ranked, dogTag, battleRoyaleStats, wtr, layout, layoutState, serviceRecordCustomization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Vehicle Customization

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__checkFittingItemsSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__deleteItemFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache, uid, itemTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getAccountDossierDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getTankmanDossierDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getTankmenIDsForTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getTankmenIDsForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getVehicleCDForTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getVehicleDossierDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeBadge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeDismissedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanID, tmanData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeSimpleItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeSimpleItemsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, typeCompDescrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__restoreItemCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, uid, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._invalidateItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, uniqueIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester._invalidateUnlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlocked, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.achievements20

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.anonymizer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.badges

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.battlePass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.battleRoyale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.blueprints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.challenges

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.doesVehicleExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.dossiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.epicMetaGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.festivity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.freeTankmenBerthsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.gameRestrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getBadgeByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badgeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getBadges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getBattleRoyaleStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getCrewSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skinID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getDismissedTankmen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getDogTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getInventoryTankmen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getInventoryTankmenRO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, nationID, innationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getItemsAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getLayout

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getLayoutState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getLayoutsVehicleCopy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getPreviousItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, invDataIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getReceivedBadges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getServiceRecordCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getStockVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getTankmen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicleCopy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicleCopyByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicleDossiersIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getWTR

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.giftSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.goodies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.hasAnyTmanInBarracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.invalidateCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.inventory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.isSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.petSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.ranked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.recycleBin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.removeUnsuitableTankmen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.requestUserDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.requestUserVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.sessionStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.shop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.stats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.tankmenInBarracksCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.tankmenStatsCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.tokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.unloadUserDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.ItemsRequester.vehicleRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.ItemsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.LOG_NOTE

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.LayoutIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.LayoutIterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.LayoutIterator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.Milestones

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "CONNECTION", 
    "DISCOUNTS", 
    "DOSSIER", 
    "ENTER", 
    "HANGAR_READY", 
    "HANGAR_SPACE", 
    "HANGAR_SPACE_VEHICLE", 
    "HANGAR_UI_READY", 
    "INVENTORY", 
    "LOAD_CONTENT", 
    "ONBOARDING_ENQUEUED", 
    "PLAYER_DATA", 
    "RECYCLE_BIN", 
    "SAVING_PDC", 
    "SHOP", 
    "SYNCHRONIZE", 
    "UPDATE_VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.Milestones._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.Milestones"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.OrCompoundPredicateCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "lookInInventory"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.CompoundPredicateCondition"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.OrCompoundPredicateCondition.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.OrCompoundPredicateCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.PredicateCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester._CriteriaCondition"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.PredicateCondition.getIntCDProtector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.PredicateCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.PredicateCondition.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.PredicateCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.RESEARCH_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "VEHICLE_TO_UNLOCK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.ItemsRequester.RESEARCH_CRITERIA.VEHICLE_TO_UNLOCK

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.RESEARCH_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.ItemsRequester.RequestCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.RequestCriteria.conditions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.RequestCriteria.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.RequestCriteria.getIntCDProtector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.RequestCriteria.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.SeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.SeasonType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.SelectDistinctFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.SkinInvData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ITEMS", 
    "OUTFITS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_reset", 
    "hasAnyTmanForFill", 
    "hasAnyTmanForReset", 
    "hasJunkTankman", 
    "itemsCache", 
    "setNeedUpdate", 
    "setResetFillEnabled", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache._reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.hasAnyTmanForFill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.hasAnyTmanForReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.hasJunkTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.setNeedUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.setResetFillEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.VEHICLE_TAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.VehicleCanInstallC11nCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_itemsCache"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.VehsMultiNationSuitableCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_selectAllSuitableItemsByVehicle", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.VehsMultiNationSuitableCriteria._selectAllSuitableItemsByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, itemTypeID, outSuitableCompDescrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.VehsMultiNationSuitableCriteria"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_selectAllSuitableItemsByVehicle", 
    "_selectAllSuitableItemsByVehicleDescr"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria._selectAllSuitableItemsByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, itemTypeID, outSuitableCompDescrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria._selectAllSuitableItemsByVehicleDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, itemTypeID, outSuitableCompDescrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester._CriteriaCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester._hasSuitableC11n

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, items)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.ItemsRequester.checkForTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vTags, tags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.collectGuiItemsCacheInvalidators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.defaultdict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.getDiffID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemdID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.getVehicleSuitablesByType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.isMainInNationGroupSafe

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.iterVehiclesWithNationGroupInOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehTypeCompDescrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.ItemsRequester.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.lfilter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.makeIntCompactDescrByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeName, nationID, itemID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shared.utils.requesters.ItemsRequester.unicode

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.decode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.decode([encoding[,errors]]) -> string or unicode

Decodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeDecodeError. Other possible values are 'ignore' and 'replace'
as well as any other name registered with codecs.register_error that is
able to handle UnicodeDecodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.encode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.encode([encoding[,errors]]) -> string or unicode

Encodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeEncodeError. Other possible values are 'ignore', 'replace' and
'xmlcharrefreplace' as well as any other name registered with
codecs.register_error that can handle UnicodeEncodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.endswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.endswith(suffix[, start[, end]]) -> bool

Return True if S ends with the specified suffix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
suffix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.find

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.find(sub [,start [,end]]) -> int

Return the lowest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.istitle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.istitle() -> bool

Return True if S is a titlecased string and there is at least one
character in S, i.e. upper- and titlecase characters may only
follow uncased characters and lowercase characters only cased ones.
Return False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.rfind

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rfind(sub [,start [,end]]) -> int

Return the highest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.rsplit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rsplit([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string, starting at the end of the string and
working to the front.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified, any whitespace string
is a separator.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.split

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.split([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified or is None, any
whitespace string is a separator and empty strings are
removed from the result.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.startswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.startswith(prefix[, start[, end]]) -> bool

Return True if S starts with the specified prefix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
prefix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.strip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.strip([chars]) -> unicode

Return a copy of the string S with leading and trailing
whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.translate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.translate(table) -> unicode

Return a copy of the string S, where all characters have been mapped
through the given translation table, which must be a mapping of
Unicode ordinals to Unicode ordinals, Unicode strings or None.
Unmapped characters are left untouched. Characters mapped to None
are deleted.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Localization and Text, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.unicode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.zip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ItemsRequester.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ItemsRequester.zip"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.hasJunkTankman (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.setNeedUpdate (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.setResetFillEnabled (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.update (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.hasAnyTmanForReset (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache.hasAnyTmanForFill (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.TankmenStatsCache._reset (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester - **IMPORTS** -> dossiers2 (Runtime module namespace reference)
- gui.shared.utils.requesters.ItemsRequester.CustomizationInvData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.CompoundPredicateCondition - **INHERITS** -> gui.shared.utils.requesters.ItemsRequester.PredicateCondition (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.CompoundPredicateCondition - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.CompoundPredicateCondition.lookInInventory (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IntCDProtectionRequestCriteria - **INHERITS** -> gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria - **INHERITS** -> gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria._selectAllSuitableItemsByVehicleDescr (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria._selectAllSuitableItemsByVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.upper (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.isnumeric (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.startswith (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.lstrip (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.rpartition (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.replace (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.isdigit (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.endswith (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.splitlines (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.expandtabs (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.strip (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.ljust (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.isdecimal (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.rjust (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.isalnum (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.rindex (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.capitalize (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.format (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.find (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.decode (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.isalpha (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.split (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.rstrip (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode._formatter_parser (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.translate (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.istitle (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.index (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.swapcase (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.islower (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.zfill (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.rsplit (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.encode (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.count (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.lower (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.join (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.center (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.partition (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.rfind (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.isspace (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode._formatter_field_name_split (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.title (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.unicode - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.unicode.isupper (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.RequestCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.RequestCriteria - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.RequestCriteria - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.RequestCriteria - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.RequestCriteria.getConditions (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.RequestCriteria - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.RequestCriteria.conditions (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.shared.utils.requesters.ItemsRequester - **IMPORTS** -> gui.shared.utils.requesters.vehicle_items_getter (Runtime module namespace reference)
- gui.shared.utils.requesters.ItemsRequester.LayoutIterator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.LayoutIterator - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.LayoutIterator.next (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.SkinInvData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.SeasonType - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.VehsMultiNationSuitableCriteria - **INHERITS** -> gui.shared.utils.requesters.ItemsRequester.VehsSuitableCriteria (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.VehsMultiNationSuitableCriteria - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.VehsMultiNationSuitableCriteria._selectAllSuitableItemsByVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.zip - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.zip.next (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.SelectDistinctFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.ItemsCollection - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.ItemsCollection - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsCollection.filter (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.shared.utils.requesters.ItemsRequester.PredicateCondition - **INHERITS** -> gui.shared.utils.requesters.ItemsRequester._CriteriaCondition (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.PredicateCondition - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.PredicateCondition.lookInInventory (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.PredicateCondition - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.PredicateCondition.getIntCDProtector (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.OrCompoundPredicateCondition - **INHERITS** -> gui.shared.utils.requesters.ItemsRequester.CompoundPredicateCondition (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.OrCompoundPredicateCondition - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.OrCompoundPredicateCondition.lookInInventory (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.ItemsRequester.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.defaultdict - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.defaultdict.copy (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.Milestones - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.Milestones - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.Milestones - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.Milestones._member_type_ (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester._CriteriaCondition - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **INHERITS** -> skeletons.gui.shared.utils.IItemsRequester (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.shop (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.sessionStats (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getItem (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getTypedItemsByCDs (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getTankmenIDsForTankman (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.vehicleRotation (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getVehicleDossierDescr (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeDismissedTankman (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.fini (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__checkFittingItemsSync (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.battlePass (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.badges (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__deleteItemFromCache (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getWTR (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.tankmenStatsCache (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester._invalidateUnlocks (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.giftSystem (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getStyles (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicles (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getAccountDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeSimpleItem (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getClanInfo (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeItem (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.hasAnyTmanInBarracks (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getInventoryTankmenRO (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.festivity (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getInventoryTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getStockVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.tokens (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getTankman (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicleCopyByCD (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.recycleBin (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.epicMetaGame (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getPreviousItem (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getTankmenIDsForVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.blueprints (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.ranked (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.isSynced (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.battleRoyale (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeBadge (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.doesVehicleExist (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.removeUnsuitableTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.dossiers (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getItemByCD (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getLayout (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeSimpleItemsByType (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.goodies (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.unloadUserDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.requestUserDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.challenges (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getItemsAsync (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getVehicleCDForTankman (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester._AccountItem (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getBadgeByID (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getCrewSkin (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicleCopy (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.stats (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getTankmanDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.gameRestrictions (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.petSystem (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getDogTag (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getReceivedBadges (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getBadges (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.invalidateCache (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.inventory (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.achievements20 (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester._invalidateItems (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehPostProgression (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getItems (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getDismissedTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.tankmenInBarracksCount (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getTankmanDossierDescr (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getVehicleDossiersIterator (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__makeTankman (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getServiceRecordCustomization (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getLayoutsVehicleCopy (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.requestUserVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.freeTankmenBerthsCount (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.anonymizer (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__restoreItemCustomState (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.request (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getBattleRoyaleStats (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.getLayoutState (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester.onDisconnected (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.ItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.ItemsRequester._ItemsRequester__getAccountDossierDescr (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.CustomizationDisplayType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.VEHICLE_TAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.InventoryPredicateCondition - **INHERITS** -> gui.shared.utils.requesters.ItemsRequester.PredicateCondition (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.InventoryPredicateCondition - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.InventoryPredicateCondition.lookInInventory (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams.invalidate (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams._make (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams._replace (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams.diff (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.GuiItemsCacheInvalidatorParams.inventory (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.shared.utils.requesters.ItemsRequester.RESEARCH_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.RESEARCH_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.RESEARCH_CRITERIA.VEHICLE_TO_UNLOCK (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.VehicleCanInstallC11nCriteria - **INHERITS** -> gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.shop (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.sessionStats (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getTypedItemsByCDs (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.vehicleRotation (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.battlePass (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.badges (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.tankmenStatsCache (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.giftSystem (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getStyles (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicles (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getAccountDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.anonymizer (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getClanInfo (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.hasAnyTmanInBarracks (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getInventoryTankmenRO (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.festivity (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getInventoryTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getStockVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.tokens (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getTankman (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicleCopyByCD (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.recycleBin (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.epicMetaGame (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getPreviousItem (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.blueprints (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.ranked (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicleDossiersIterator (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.battleRoyale (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.doesVehicleExist (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.removeUnsuitableTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.dossiers (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getItemByCD (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getLayout (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.goodies (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.requestUserDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.challenges (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getItemsAsync (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.unloadUserDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getBadgeByID (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getCrewSkin (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehicleCopy (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.stats (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getTankmanDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.gameRestrictions (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.petSystem (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getDogTag (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getReceivedBadges (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getBadges (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.invalidateCache (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.inventory (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.achievements20 (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getVehPostProgression (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getItems (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getDismissedTankmen (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.tankmenInBarracksCount (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getItem (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getWTR (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getServiceRecordCustomization (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getLayoutsVehicleCopy (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.requestUserVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.freeTankmenBerthsCount (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getBattleRoyaleStats (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.getLayoutState (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsRequester.onDisconnected (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.utils.requesters.ItemsRequester.IntCDProtector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.IntCDProtector - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IntCDProtector.isUnlinked (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IntCDProtector - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IntCDProtector.isTriggered (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.utils.requesters.ItemsRequester - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.shared.utils.requesters.ItemsRequester - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.utils.requesters.ItemsRequester.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.range - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.range.count (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.range - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.range.index (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.range - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.range.stop (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.range - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.range.start (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.range - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.range.step (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.range - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.range._newrange__getitem_slice (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.NegativeCompoundPredicateCondition - **INHERITS** -> gui.shared.utils.requesters.ItemsRequester.CompoundPredicateCondition (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.NegativeCompoundPredicateCondition - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.NegativeCompoundPredicateCondition.lookInInventory (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.shared.utils.requesters.ItemsRequester.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsCache.items (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ItemsRequester.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.utils.requesters.ItemsRequester.IItemsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsCache.update (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsCache.fini (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsCache.init (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IItemsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.isExistsFor (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.isDisabledFor (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.isEnabled (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.getSettings (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.getInvalidProgressions (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.processVehExtData (Runtime class dictionary)
- gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.shared.utils.requesters.ItemsRequester.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled (Runtime class dictionary)