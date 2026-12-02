# web.web_client_api.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.common
- **Objects:** 64
- **Updated:** 2026-12-02 11:23:41

## Objects

### web.web_client_api.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "CompensationSpec", 
    "CompensationType", 
    "Enum", 
    "ItemPackEntry", 
    "ItemPackType", 
    "ItemPackTypeGroup", 
    "MONEY_UNDEFINED", 
    "SPA_ID_TYPES", 
    "ShopItemType", 
    "TManGender", 
    "TManLocation", 
    "VehicleOfferEntry", 
    "_Enum", 
    "absolute_import", 
    "getItemPackByGroupAndName", 
    "itertools", 
    "long", 
    "namedtuple", 
    "sanitizeResPath", 
    "unique"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.CONST_CONTAINER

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

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.CompensationSpec

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CompensationSpec(type, value, count)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "type", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.CompensationSpec._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.CompensationSpec"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.CompensationSpec._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CompensationSpec object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.CompensationSpec"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.CompensationSpec._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CompensationSpec object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.CompensationSpec"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.CompensationSpec.count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.CompensationSpec"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.CompensationSpec.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.CompensationSpec"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.CompensationSpec.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.CompensationSpec"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.CompensationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "MONEY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.Enum"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.Enum"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.ItemPackEntry

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ItemPackEntry(type, id, count, groupID, compensation, iconSource, title, description, extra)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compensation", 
    "count", 
    "description", 
    "extra", 
    "groupID", 
    "iconSource", 
    "id", 
    "title", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.ItemPackEntry._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.ItemPackEntry._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ItemPackEntry object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.ItemPackEntry._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ItemPackEntry object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.ItemPackEntry.compensation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.ItemPackEntry.count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.ItemPackEntry.description

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.ItemPackEntry.extra

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.ItemPackEntry.groupID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.ItemPackEntry.iconSource

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.ItemPackEntry.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.ItemPackEntry.title

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.ItemPackEntry.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.ItemPackType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 92, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ATTACHMENT", 
    "BADGE", 
    "BLUEPRINT", 
    "BLUEPRINT_ANY", 
    "BLUEPRINT_INTELEGENCE_DATA", 
    "BLUEPRINT_NATIONAL", 
    "BLUEPRINT_NATIONAL_ANY", 
    "BLUEPRINT_NATIONAL_RANDOM", 
    "CAMOUFLAGE_ALL", 
    "CAMOUFLAGE_DESERT", 
    "CAMOUFLAGE_SUMMER", 
    "CAMOUFLAGE_WINTER", 
    "CREW_100", 
    "CREW_50", 
    "CREW_75", 
    "CREW_BOOK", 
    "CREW_BOOK_BROCHURE", 
    "CREW_BOOK_BROCHURE_RANDOM", 
    "CREW_BOOK_CREW_BOOK", 
    "CREW_BOOK_GUIDE", 
    "CREW_BOOK_GUIDE_RANDOM", 
    "CREW_BOOK_MANUAL_RANDOM", 
    "CREW_BOOK_PERSONAL_BOOK", 
    "CREW_BOOK_RANDOM", 
    "CREW_BOOK_UNIVERSAL_BOOK", 
    "CREW_BOOK_UNIVERSAL_BROCHURE", 
    "CREW_BOOK_UNIVERSAL_GUIDE", 
    "CREW_BUNDLE", 
    "CREW_CUSTOM", 
    "CUSTOM_BATTLE_PASS_POINTS", 
    "CUSTOM_BPCOIN", 
    "CUSTOM_CREDITS", 
    "CUSTOM_CREW_100", 
    "CUSTOM_CRYSTAL", 
    "CUSTOM_EQUIP_COIN", 
    "CUSTOM_EQUIP_COIN_EXTERNAL", 
    "CUSTOM_EVENT_COIN", 
    "CUSTOM_EVENT_COIN_EXTERNAL", 
    "CUSTOM_FREE_XP", 
    "CUSTOM_GOLD", 
    "CUSTOM_PREMIUM", 
    "CUSTOM_PREMIUM_PLUS", 
    "CUSTOM_REFERRAL_CREW", 
    "CUSTOM_SEVERAL_SLOTS", 
    "CUSTOM_SLOT", 
    "CUSTOM_SUPPLY_POINT", 
    "CUSTOM_X3_CREW_BONUS", 
    "CUSTOM_X5_BATTLE_BONUS", 
    "DECAL_1", 
    "DECAL_2", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KITS", 
    "FRONTLINE_TOKEN", 
    "GOODIE_CREDITS", 
    "GOODIE_CREW_EXPERIENCE", 
    "GOODIE_EXPERIENCE", 
    "GOODIE_FREE_AND_CREW_EXPERIENCE", 
    "GOODIE_FREE_EXPERIENCE", 
    "GOODIE_FRONTLINE_EXPERIENCE", 
    "GOODIE_GOLD", 
    "GOODIE_RECERTIFICATIONFORM", 
    "ITEM_CREW_SKIN", 
    "ITEM_DEVICE", 
    "ITEM_EQUIPMENT", 
    "ITEM_SHELL", 
    "MODIFICATION", 
    "OFFER", 
    "OFFER_BATTLE_BOOSTER", 
    "OFFER_BROCHURE", 
    "PAINT_ALL", 
    "PAINT_DESERT", 
    "PAINT_SUMMER", 
    "PAINT_WINTER", 
    "PERSONAL_NUMBER", 
    "PLAYER_BADGE", 
    "PROJECTION_DECAL", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "SINGLE_ACHIEVEMENTS", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN_INFO", 
    "VEHICLE", 
    "VEHICLE_AT_SPG", 
    "VEHICLE_HEAVY", 
    "VEHICLE_LIGHT", 
    "VEHICLE_MEDIUM", 
    "VEHICLE_SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.ItemPackTypeGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "CREW", 
    "CREW_BOOKS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DECAL", 
    "DISCOUNT", 
    "GOODIE", 
    "ITEM", 
    "MODIFICATION", 
    "OFFER", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.ShopItemType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ATTACHMENT", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "CAMOUFLAGE", 
    "CREW", 
    "CREW_BOOKS", 
    "DECAL", 
    "DEVICE", 
    "EMBLEM", 
    "ENHANCEMENT", 
    "EQUIPMENT", 
    "INSCRIPTION", 
    "MODIFICATION", 
    "MODULE", 
    "PAINT", 
    "PREMIUM", 
    "PROJECTION_DECAL", 
    "SHELL", 
    "STYLE", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.common.TManGender

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "FEMALE", 
    "MALE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "web.web_client_api.common._Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.TManGender._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.TManGender"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.TManLocation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BARRACKS", 
    "DEMOBILIZED", 
    "NEWBIES", 
    "TANKS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "web.web_client_api.common._Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.TManLocation._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.TManLocation"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.VehicleOfferEntry

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleOfferEntry(id, eventType, rent, crew, name, label, left, buyPrice, bestOffer, buyParams, preferred)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bestOffer", 
    "buyParams", 
    "buyPrice", 
    "crew", 
    "eventType", 
    "id", 
    "label", 
    "left", 
    "name", 
    "preferred", 
    "rent"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.common.VehicleOfferEntry._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.common.VehicleOfferEntry._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehicleOfferEntry object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.common.VehicleOfferEntry._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehicleOfferEntry object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.common.VehicleOfferEntry.bestOffer

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.common.VehicleOfferEntry.buyParams

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.common.VehicleOfferEntry.buyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.common.VehicleOfferEntry.crew

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.common.VehicleOfferEntry.eventType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases, Vehicles

### web.web_client_api.common.VehicleOfferEntry.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.common.VehicleOfferEntry.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.common.VehicleOfferEntry.left

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.common.VehicleOfferEntry.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.common.VehicleOfferEntry.preferred

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.common.VehicleOfferEntry.rent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.common._Enum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "hasValue"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common._Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common._Enum"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common._Enum.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common._Enum"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.getItemPackByGroupAndName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.common.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.long"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.common.long"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.common.sanitizeResPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (relPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### web.web_client_api.common.unique

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enumeration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.web_client_api.common.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.common.Enum - **DECLARES_METHOD** -> web.web_client_api.common.Enum._member_type_ (Runtime class dictionary)
- web.web_client_api.common.Enum - **DECLARES_METHOD** -> web.web_client_api.common.Enum._convert (Runtime class dictionary)
- web.web_client_api.common.VehicleOfferEntry - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.common.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.common.VehicleOfferEntry.bestOffer (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry - **DECLARES_METHOD** -> web.web_client_api.common.VehicleOfferEntry._make (Runtime class dictionary)
- web.web_client_api.common.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.common.VehicleOfferEntry.eventType (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.common.VehicleOfferEntry.preferred (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry - **DECLARES_METHOD** -> web.web_client_api.common.VehicleOfferEntry._replace (Runtime class dictionary)
- web.web_client_api.common.VehicleOfferEntry - **DECLARES_METHOD** -> web.web_client_api.common.VehicleOfferEntry._asdict (Runtime class dictionary)
- web.web_client_api.common.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.common.VehicleOfferEntry.rent (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.common.VehicleOfferEntry.crew (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.common.VehicleOfferEntry.buyParams (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.common.VehicleOfferEntry.id (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.common.VehicleOfferEntry.name (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.common.VehicleOfferEntry.buyPrice (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.common.VehicleOfferEntry.label (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.common.VehicleOfferEntry.left (Runtime property descriptor)
- web.web_client_api.common.CompensationType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.common.ItemPackTypeGroup - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.common.CompensationSpec - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.common.CompensationSpec - **DECLARES_PROPERTY** -> web.web_client_api.common.CompensationSpec.count (Runtime property descriptor)
- web.web_client_api.common.CompensationSpec - **DECLARES_METHOD** -> web.web_client_api.common.CompensationSpec._make (Runtime class dictionary)
- web.web_client_api.common.CompensationSpec - **DECLARES_PROPERTY** -> web.web_client_api.common.CompensationSpec.value (Runtime property descriptor)
- web.web_client_api.common.CompensationSpec - **DECLARES_METHOD** -> web.web_client_api.common.CompensationSpec._replace (Runtime class dictionary)
- web.web_client_api.common.CompensationSpec - **DECLARES_METHOD** -> web.web_client_api.common.CompensationSpec._asdict (Runtime class dictionary)
- web.web_client_api.common.CompensationSpec - **DECLARES_PROPERTY** -> web.web_client_api.common.CompensationSpec.type (Runtime property descriptor)
- web.web_client_api.common.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.common.CONST_CONTAINER - **DECLARES_METHOD** -> web.web_client_api.common.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- web.web_client_api.common.CONST_CONTAINER - **DECLARES_METHOD** -> web.web_client_api.common.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- web.web_client_api.common.CONST_CONTAINER - **DECLARES_METHOD** -> web.web_client_api.common.CONST_CONTAINER.getIterator (Runtime class dictionary)
- web.web_client_api.common.CONST_CONTAINER - **DECLARES_METHOD** -> web.web_client_api.common.CONST_CONTAINER.hasValue (Runtime class dictionary)
- web.web_client_api.common.CONST_CONTAINER - **DECLARES_METHOD** -> web.web_client_api.common.CONST_CONTAINER.ALL (Runtime class dictionary)
- web.web_client_api.common.CONST_CONTAINER - **DECLARES_METHOD** -> web.web_client_api.common.CONST_CONTAINER.hasKey (Runtime class dictionary)
- web.web_client_api.common.TManLocation - **INHERITS** -> web.web_client_api.common._Enum (Runtime class __bases__)
- web.web_client_api.common.TManLocation - **DECLARES_METHOD** -> web.web_client_api.common.TManLocation._member_type_ (Runtime class dictionary)
- web.web_client_api.common.ItemPackEntry - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.common.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.common.ItemPackEntry.description (Runtime property descriptor)
- web.web_client_api.common.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.common.ItemPackEntry.extra (Runtime property descriptor)
- web.web_client_api.common.ItemPackEntry - **DECLARES_METHOD** -> web.web_client_api.common.ItemPackEntry._make (Runtime class dictionary)
- web.web_client_api.common.ItemPackEntry - **DECLARES_METHOD** -> web.web_client_api.common.ItemPackEntry._replace (Runtime class dictionary)
- web.web_client_api.common.ItemPackEntry - **DECLARES_METHOD** -> web.web_client_api.common.ItemPackEntry._asdict (Runtime class dictionary)
- web.web_client_api.common.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.common.ItemPackEntry.id (Runtime property descriptor)
- web.web_client_api.common.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.common.ItemPackEntry.count (Runtime property descriptor)
- web.web_client_api.common.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.common.ItemPackEntry.title (Runtime property descriptor)
- web.web_client_api.common.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.common.ItemPackEntry.iconSource (Runtime property descriptor)
- web.web_client_api.common.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.common.ItemPackEntry.compensation (Runtime property descriptor)
- web.web_client_api.common.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.common.ItemPackEntry.type (Runtime property descriptor)
- web.web_client_api.common.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.common.ItemPackEntry.groupID (Runtime property descriptor)
- web.web_client_api.common.ItemPackType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.common.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.common.long - **DECLARES_METHOD** -> web.web_client_api.common.long.conjugate (Runtime class dictionary)
- web.web_client_api.common.long - **DECLARES_METHOD** -> web.web_client_api.common.long.bit_length (Runtime class dictionary)
- web.web_client_api.common._Enum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- web.web_client_api.common._Enum - **DECLARES_METHOD** -> web.web_client_api.common._Enum._member_type_ (Runtime class dictionary)
- web.web_client_api.common._Enum - **DECLARES_METHOD** -> web.web_client_api.common._Enum.hasValue (Runtime class dictionary)
- web.web_client_api.common - **IMPORTS** -> itertools (Runtime module namespace reference)
- web.web_client_api.common.TManGender - **INHERITS** -> web.web_client_api.common._Enum (Runtime class __bases__)
- web.web_client_api.common.TManGender - **DECLARES_METHOD** -> web.web_client_api.common.TManGender._member_type_ (Runtime class dictionary)
- web.web_client_api.common.ShopItemType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)