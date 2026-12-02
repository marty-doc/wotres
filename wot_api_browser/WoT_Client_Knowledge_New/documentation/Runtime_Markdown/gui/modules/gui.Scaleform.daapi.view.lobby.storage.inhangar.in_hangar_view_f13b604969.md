# gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view
- **Objects:** 90
- **Updated:** 2026-12-02 11:02:00

## Objects

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/in_hangar_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "REQ_CRITERIA", 
    "STORAGE", 
    "STORAGE_CONSTANTS", 
    "StorageCategoryInHangarDataVO", 
    "StorageCategoryInHangarView", 
    "StorageCategoryInHangarViewMeta", 
    "StorageVehicleFilterPopover", 
    "VehiclesFilterPopover", 
    "_RENT_TAB_DATA", 
    "_SEARCH_INPUT_MAX_CHARS", 
    "_TABS_DATA", 
    "absolute_import", 
    "dependency", 
    "namedtuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.STORAGE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 125, 
  "attribute_names": [
    "BLUEPRINTS_BUTTONLABEL_GOTOBLUEPRINTS", 
    "BLUEPRINTS_CARD_ADDITIONAL", 
    "BLUEPRINTS_CARD_CONVERTAVAILABLE", 
    "BLUEPRINTS_CARD_CONVERTREQUIRED", 
    "BLUEPRINTS_CARD_PLUS", 
    "BLUEPRINTS_CAROUSEL_TITLE", 
    "BLUEPRINTS_CHECKBOX_LABEL", 
    "BLUEPRINTS_NATIONBAR_TITLE", 
    "BLUEPRINTS_NOITEMS_DISCOUNT_BODY", 
    "BLUEPRINTS_NOITEMS_DISCOUNT_HEADER", 
    "BLUEPRINTS_NOITEMS_FILL_BODY", 
    "BLUEPRINTS_NOITEMS_FILL_HEADER", 
    "BLUEPRINTS_NOITEMS_RECEIVE_BODY", 
    "BLUEPRINTS_NOITEMS_RECEIVE_HEADER", 
    "BLUEPRINTS_TITLE", 
    "BUTTONDECONSTRUCT_TOOLTIP_BODY", 
    "BUTTONDECONSTRUCT_TOOLTIP_HEADER", 
    "BUTTONLABEL_ACTIVATE", 
    "BUTTONLABEL_PREVIEW", 
    "BUTTONLABEL_REMOVE", 
    "BUTTONLABEL_RESTORE", 
    "BUTTONLABEL_SELECT", 
    "BUTTONLABEL_SELL", 
    "BUTTONSELL_TOOLTIP_BODY", 
    "BUTTONSELL_TOOLTIP_HEADER", 
    "BUTTONUPGRADE_TOOLTIP_BODY", 
    "CARD_ATTACHMENT_HOVER_PARTOFBUNDLE_LABEL", 
    "CARD_CANNOTSELLTITLE", 
    "CARD_VEHICLE_HOVER_MAXADDITIONALPRICELABEL", 
    "CARD_VEHICLE_HOVER_RESTOREAVAILABLELABEL", 
    "CARD_VEHICLE_TRADEOFFPRICELABEL", 
    "CREWBOOKS_FILTERS_NATION", 
    "CREWBOOKS_FILTERS_NATION_ALL", 
    "CREWBOOKS_FILTERS_TITLE", 
    "CREWBOOKS_NOITEMS_INFO", 
    "CUSTOMIZATIONSUITABLEFORALL_LABEL", 
    "CUSTOMIZATIONSUITABLE_LABEL", 
    "CUSTOMIZATION_NOITEMS_NAVIGATIONBUTTON", 
    "CUSTOMIZATION_NOITEMS_TITLE", 
    "CUSTOMIZATION_SECTIONTITLE", 
    "DEVICES_FILTERS_ALL", 
    "DEVICES_FILTERS_DELUXE", 
    "DEVICES_FILTERS_MODERNIZED", 
    "DEVICES_FILTERS_SIMPLE", 
    "DEVICES_FILTERS_TROPHY", 
    "EQUIPMENT_COOLDOWN", 
    "EQUIPMENT_EXTENDEDDESCRIPTION", 
    "FILTER_NORESULTSBTN_LABEL", 
    "FILTER_SOMETIERSONLYMESSAGE", 
    "FILTER_WARNINGMESSAGE", 
    "FORSELL_NOITEMS_TITLE", 
    "FORSELL_SECTIONTITLE", 
    "INHANGAR_FILTERTITLE", 
    "INHANGAR_NOIMAGE", 
    "INHANGAR_NOITEMS_ALLTAB_TITLE", 
    "INHANGAR_NOITEMS_RENTTAB_TITLE", 
    "INHANGAR_NOITEMS_RESTORETAB_TITLE", 
    "INHANGAR_SECTIONTITLE", 
    "INHANGAR_TABS_ALL", 
    "INHANGAR_TABS_RENT", 
    "INHANGAR_TABS_RESTORE", 
    "INVENTORY_FILTERTYPE_CONSUMABLES", 
    "INVENTORY_FILTERTYPE_INSTRUCTIONS", 
    "INVENTORY_FILTERTYPE_OTHER", 
    "MARKEVERYTHING", 
    "MODULECOMPATIBLE_LABEL", 
    "MODULECOMPATIBLE_MOREVEHICLES", 
    "NOTAVAILABLE_NAVIGATIONBUTTON", 
    "NOTAVAILABLE_TITLE", 
    "OFFERS_EXPIRATION", 
    "OFFERS_GIFTAMOUNT", 
    "OFFERS_GIFTSTITLE", 
    "OFFERS_NOITEMS_TITLE", 
    "OFFERS_SECTIONTITLE", 
    "OPTDEVICE_HOVER_EFFECT", 
    "PERSONALRESERVES_ACTIVECOUNTLABEL", 
    "PERSONALRESERVES_CARD_ACTIVATED", 
    "PERSONALRESERVES_CARD_NOTAVAILABLE", 
    "PERSONALRESERVES_DURATIONFILTER_BTN_LABEL", 
    "PERSONALRESERVES_DURATIONFILTER_LABEL", 
    "PERSONALRESERVES_FILTERTITLE", 
    "PERSONALRESERVES_NAVIGATETOSHOPLABEL", 
    "PERSONALRESERVES_NOITEMS_TITLE", 
    "PERSONALRESERVES_SECTIONTITLE", 
    "PERSONALRESERVES_TYPEFILTER_LABEL", 
    "RESTORETIMELEFT_TIMELESS", 
    "SHELLCOMPATIBLE_LABEL", 
    "SHELLCOMPATIBLE_MOREGUNS", 
    "STORAGE_BALANCELABEL", 
    "STORAGE_FILTERTITLE", 
    "STORAGE_NOITEMS_NAVIGATIONBUTTON", 
    "STORAGE_NOITEMS_TITLE", 
    "STORAGE_NOITEMS_TITLESHORT", 
    "STORAGE_SECTIONTITLE", 
    "STORAGE_TABS_ALL", 
    "STORAGE_TABS_CONSUMABLE", 
    "STORAGE_TABS_CREWBOOKS", 
    "STORAGE_TABS_DEVICES_FILTER_TYPE_LABEL", 
    "STORAGE_TABS_EQUIPMENT", 
    "STORAGE_TABS_MODULES", 
    "STORAGE_TABS_MODULES_FILTER_APPROPRIATE_LABEL", 
    "STORAGE_TABS_MODULES_FILTER_TYPE_LABEL", 
    "STORAGE_TABS_SHELLS", 
    "STORAGE_TABS_SHELLS_FILTER_APPROPRIATE_LABEL", 
    "STORAGE_TABS_SHELLS_FILTER_TYPE_LABEL", 
    "STORAGE_VEHICLESELECTPOPOVER_LABEL", 
    "STYLEPREVIEW_TOOLTIP", 
    "VEHICLESELECTPOPOVER_NOVEHICLES", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_LEVEL", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_LEVEL_BODY", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_LEVEL_HEADER", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_NATION", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_NATION_BODY", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_NATION_HEADER", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TITLE", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TITLE_BODY", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TITLE_HEADER", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TYPE", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TYPE_BODY", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TYPE_HEADER", 
    "VEHICLESELECTPOPOVER_VEHICLENAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.STORAGE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BLUEPRINTS", 
    "BLUEPRINTS_VIEW", 
    "CUSTOMIZATION", 
    "CUSTOMIZATION_VIEW", 
    "FOR_SELL", 
    "FOR_SELL_VIEW", 
    "INVENTORY_TAB_ALL", 
    "INVENTORY_TAB_CONSUMABLE", 
    "INVENTORY_TAB_CREW_BOOKS", 
    "INVENTORY_TAB_EQUIPMENT", 
    "INVENTORY_TAB_MODULES", 
    "INVENTORY_TAB_SHELLS", 
    "IN_HANGAR", 
    "IN_HANGAR_ALL_VEHICLES_TAB", 
    "IN_HANGAR_RENT_VEHICLES_TAB", 
    "IN_HANGAR_RESTORE_VEHICLES_TAB", 
    "IN_HANGAR_VIEW", 
    "OFFERS", 
    "OFFERS_VIEW", 
    "PERSONAL_RESERVES", 
    "PERSONAL_RESERVES_VIEW", 
    "SESSION_TIMEOUT", 
    "STORAGE", 
    "STORAGE_CONSUMABLES_TAB", 
    "STORAGE_CREW_BOOKS_TAB", 
    "STORAGE_DEVICES_TAB", 
    "STORAGE_MODULES_TAB", 
    "STORAGE_REGULAR_ITEMS_TAB", 
    "STORAGE_SHELLS_TAB", 
    "STORAGE_VIEW", 
    "VEHICLES_TAB_ALL", 
    "VEHICLES_TAB_RENT", 
    "VEHICLES_TAB_RESTORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

StorageCategoryInHangarDataVO(displayString, isZeroCount, shouldShow, searchInputLabel, searchInputName, searchInputTooltip, searchInputMaxChars)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "displayString", 
    "isZeroCount", 
    "searchInputLabel", 
    "searchInputMaxChars", 
    "searchInputName", 
    "searchInputTooltip", 
    "shouldShow"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new StorageCategoryInHangarDataVO object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new StorageCategoryInHangarDataVO object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.displayString

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.isZeroCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.searchInputLabel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.searchInputMaxChars

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.searchInputName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.searchInputTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.shouldShow

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_StorageCategoryInHangarView__canShowRentTab", 
    "_itemsCache", 
    "_populate", 
    "getTabsData", 
    "setActiveState", 
    "setActiveTab"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.StorageCategoryInHangarViewMeta.StorageCategoryInHangarViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView._StorageCategoryInHangarView__canShowRentTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView.getTabsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView.setActiveState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView.setActiveTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setTabsDataS", 
    "setActiveState"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarViewMeta.as_setTabsDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarViewMeta.setActiveState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageVehicleFilterPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getInitialVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageVehicleFilterPopover._getInitialVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters, xpRateMultiplier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageVehicleFilterPopover"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_VehiclesFilterPopover__getRoleVO", 
    "_VehiclesFilterPopover__getRolesLabel", 
    "_VehiclesFilterPopover__getSeenEnties", 
    "_VehiclesFilterPopover__getSelectedVehType", 
    "_VehiclesFilterPopover__markAsSeen", 
    "_VehiclesFilterPopover__onCarouselSwitched", 
    "_dispose", 
    "_generateMapping", 
    "_getInitialVO", 
    "_getUpdateVO", 
    "_packSpecial", 
    "_update", 
    "changeFilter", 
    "changeSearchNameVehicle", 
    "itemsCache", 
    "setTankCarousel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__getRoleVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (role, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__getRolesLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__getSeenEnties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__getSelectedVehType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__markAsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entry)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__onCarouselSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._generateMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hasRented, hasEvent, hasRoles, hasCustomization, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._getInitialVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters, xpRateMultiplier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._getUpdateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._packSpecial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entry, filterCtx, isSelected, tooltipRes, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover.changeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover.changeSearchNameVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inputText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover.setTankCarousel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, carousel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view._SEARCH_INPUT_MAX_CHARS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarViewMeta.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarViewMeta.as_setTabsDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.STORAGE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageVehicleFilterPopover - **INHERITS** -> gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageVehicleFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageVehicleFilterPopover._getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.searchInputLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.displayString (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.shouldShow (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.searchInputMaxChars (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.searchInputTooltip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.isZeroCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarDataVO.searchInputName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover - **INHERITS** -> gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__getSeenEnties (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._getUpdateVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__getSelectedVehType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__getRoleVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__onCarouselSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._packSpecial (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover.changeSearchNameVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover.setTankCarousel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._generateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__markAsSeen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover.changeFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.VehiclesFilterPopover._VehiclesFilterPopover__getRolesLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView - **INHERITS** -> gui.Scaleform.daapi.view.meta.StorageCategoryInHangarViewMeta.StorageCategoryInHangarViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView.getTabsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView._StorageCategoryInHangarView__canShowRentTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.StorageCategoryInHangarView.setActiveTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view.STORAGE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)