# items.components.supply_slots_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.components.supply_slots_components
- **Objects:** 136
- **Updated:** 2026-12-02 11:20:12

## Objects

### items.components.supply_slots_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/components/supply_slots_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "Any", 
    "BasicItem", 
    "CategoriesHolder", 
    "DataSection", 
    "Dict", 
    "EQUIPMENT_TYPES", 
    "EpicEquipmentSlot", 
    "EquipmentSlot", 
    "ITEM_TYPES", 
    "NONE_INDEX", 
    "Optional", 
    "OptionalDeviceSlot", 
    "ResMgr", 
    "Set", 
    "ShellSlot", 
    "SlotCategories", 
    "SoftException", 
    "SupplySlot", 
    "SupplySlotsCache", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Type", 
    "WeakMixin", 
    "_ITEM_TYPE_TO_SLOT_TYPE", 
    "absolute_import", 
    "getItemByCompactDescr", 
    "getSlotByItemTypeName", 
    "importClass", 
    "makeIntCompactDescrByID", 
    "parseIntCompactDescr", 
    "vehicles", 
    "viewitems"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.BasicItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_getDescription", 
    "compactDescr", 
    "copy", 
    "description", 
    "i18n", 
    "id", 
    "itemTypeName", 
    "longDescriptionSpecial", 
    "name", 
    "shortDescriptionSpecial", 
    "shortUserString", 
    "tags", 
    "typeID", 
    "userString"
  ], 
  "bases": [
    "items.components.legacy_stuff.NoLegacyStuff"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.BasicItem._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.BasicItem"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.BasicItem.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.BasicItem"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.BasicItem.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.supply_slots_components.BasicItem"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.BasicItem.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.supply_slots_components.BasicItem"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.BasicItem.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.supply_slots_components.BasicItem"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.BasicItem.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.supply_slots_components.BasicItem"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.BasicItem.shortUserString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.supply_slots_components.BasicItem"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.BasicItem.userString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.supply_slots_components.BasicItem"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.CategoriesHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "categories", 
    "checkIntersection"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.CategoriesHolder.checkIntersection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.CategoriesHolder"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.supply_slots_components.DataSection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "asBinary", 
    "asBlob", 
    "asBool", 
    "asFloat", 
    "asInt", 
    "asInt64", 
    "asMatrix", 
    "asString", 
    "asVector2", 
    "asVector3", 
    "asVector4", 
    "asWideString", 
    "child", 
    "childName", 
    "cleanName", 
    "copy", 
    "copyToZip", 
    "createSection", 
    "createSectionFromString", 
    "deleteSection", 
    "getFirstIndex", 
    "has_key", 
    "insertSection", 
    "isAttribute", 
    "isNameClean", 
    "items", 
    "keys", 
    "name", 
    "parentSection", 
    "readBlob", 
    "readBool", 
    "readFloat", 
    "readFloats", 
    "readInt", 
    "readInt64", 
    "readInts", 
    "readMatrix", 
    "readString", 
    "readStrings", 
    "readVector2", 
    "readVector2s", 
    "readVector3", 
    "readVector3s", 
    "readVector4", 
    "readVector4s", 
    "readWideString", 
    "readWideStrings", 
    "references", 
    "rootSection", 
    "save", 
    "values", 
    "write", 
    "writeBlob", 
    "writeBool", 
    "writeFloat", 
    "writeFloats", 
    "writeInt", 
    "writeInt64", 
    "writeInts", 
    "writeMatrix", 
    "writeString", 
    "writeStrings", 
    "writeVector2", 
    "writeVector2s", 
    "writeVector3", 
    "writeVector3s", 
    "writeVector4", 
    "writeWideString", 
    "writeWideStrings", 
    "writewriteVector4sBlob"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.supply_slots_components.DataSection.asBinary

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.supply_slots_components.DataSection.asBlob

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.supply_slots_components.DataSection.asBool

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.supply_slots_components.DataSection.asFloat

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.supply_slots_components.DataSection.asInt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.supply_slots_components.DataSection.asInt64

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.supply_slots_components.DataSection.asMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.supply_slots_components.DataSection.asString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.supply_slots_components.DataSection.asVector2

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.supply_slots_components.DataSection.asVector3

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.supply_slots_components.DataSection.asVector4

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.supply_slots_components.DataSection.asWideString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.supply_slots_components.DataSection.child

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

child(self: ResMgr.DataSection, arg0: int) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, XML and Game Configuration

### items.components.supply_slots_components.DataSection.childName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

childName(self: ResMgr.DataSection, arg0: int) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.cleanName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cleanName(self: ResMgr.DataSection) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, XML and Game Configuration

### items.components.supply_slots_components.DataSection.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

copy(self: ResMgr.DataSection, arg0: ResMgr.DataSection) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, XML and Game Configuration

### items.components.supply_slots_components.DataSection.copyToZip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

copyToZip(self: ResMgr.DataSection) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, XML and Game Configuration

### items.components.supply_slots_components.DataSection.createSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

createSection(self: ResMgr.DataSection, arg0: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.createSectionFromString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

createSectionFromString(self: ResMgr.DataSection, arg0: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.deleteSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

deleteSection(self: ResMgr.DataSection, arg0: Union[unicode, ResMgr.DataSection]) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.getFirstIndex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getFirstIndex(self: ResMgr.DataSection, arg0: unicode) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.has_key

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

has_key(self: ResMgr.DataSection, arg0: unicode) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.insertSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

insertSection(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.isAttribute

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** XML and Game Configuration, Entities and Components, User Interface, Resources and Configuration

### items.components.supply_slots_components.DataSection.isNameClean

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isNameClean(self: ResMgr.DataSection) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, XML and Game Configuration

### items.components.supply_slots_components.DataSection.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

items(self: ResMgr.DataSection) -> list

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, XML and Game Configuration

### items.components.supply_slots_components.DataSection.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

keys(self: ResMgr.DataSection) -> list

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, XML and Game Configuration

### items.components.supply_slots_components.DataSection.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.supply_slots_components.DataSection.parentSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

parentSection(self: ResMgr.DataSection) -> ResMgr.DataSection

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, XML and Game Configuration

### items.components.supply_slots_components.DataSection.readBlob

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readBlob(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, File System and Packages, User Interface

### items.components.supply_slots_components.DataSection.readBool

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readBool(self: ResMgr.DataSection, path: unicode, default: Optional[bool] = None) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, File System and Packages, User Interface

### items.components.supply_slots_components.DataSection.readFloat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readFloat(self: ResMgr.DataSection, path: unicode, default: Optional[float] = None) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, File System and Packages, User Interface

### items.components.supply_slots_components.DataSection.readFloats

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readFloats(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.readInt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readInt(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, File System and Packages, User Interface

### items.components.supply_slots_components.DataSection.readInt64

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readInt64(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, File System and Packages, User Interface

### items.components.supply_slots_components.DataSection.readInts

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readInts(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.readMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readMatrix(self: ResMgr.DataSection, path: unicode, default: Optional[Matrix] = None) -> Matrix

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, File System and Packages, User Interface

### items.components.supply_slots_components.DataSection.readString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> str

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, File System and Packages, User Interface

### items.components.supply_slots_components.DataSection.readStrings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.readVector2

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector2(self: ResMgr.DataSection, path: unicode, default: Optional[Vector2] = None) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, File System and Packages, User Interface

### items.components.supply_slots_components.DataSection.readVector2s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector2s(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.readVector3

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector3(self: ResMgr.DataSection, path: unicode, default: Optional[Vector3] = None) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, File System and Packages, User Interface

### items.components.supply_slots_components.DataSection.readVector3s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector3s(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.readVector4

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector4(self: ResMgr.DataSection, path: unicode, default: Optional[Vector4] = None) -> Vector4

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, File System and Packages, User Interface

### items.components.supply_slots_components.DataSection.readVector4s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector4s(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.readWideString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readWideString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, File System and Packages, User Interface

### items.components.supply_slots_components.DataSection.readWideStrings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readWideStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.references

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.supply_slots_components.DataSection.rootSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

rootSection(self: ResMgr.DataSection) -> ResMgr.DataSection

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, XML and Game Configuration

### items.components.supply_slots_components.DataSection.save

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

save(self: ResMgr.DataSection, path: unicode = u'') -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, File System and Packages, User Interface

### items.components.supply_slots_components.DataSection.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

values(self: ResMgr.DataSection) -> list

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, XML and Game Configuration

### items.components.supply_slots_components.DataSection.write

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

write(self: ResMgr.DataSection, arg0: unicode, arg1: Union[unicode, unicode, int, int, float, Vector2, Vector3, Vector4, Matrix, bool]) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.writeBlob

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeBlob(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.writeBool

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeBool(self: ResMgr.DataSection, arg0: unicode, arg1: bool) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.writeFloat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeFloat(self: ResMgr.DataSection, arg0: unicode, arg1: float) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.writeFloats

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeFloats(self: ResMgr.DataSection, arg0: unicode, arg1: List[float]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.writeInt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeInt(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.writeInt64

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeInt64(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.writeInts

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeInts(self: ResMgr.DataSection, arg0: unicode, arg1: List[int]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.writeMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeMatrix(self: ResMgr.DataSection, arg0: unicode, arg1: Matrix) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.writeString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.writeStrings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.writeVector2

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector2(self: ResMgr.DataSection, arg0: unicode, arg1: Vector2) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.writeVector2s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector2s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector2]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.writeVector3

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector3(self: ResMgr.DataSection, arg0: unicode, arg1: Vector3) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.writeVector3s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector3s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector3]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.writeVector4

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector4(self: ResMgr.DataSection, arg0: unicode, arg1: Vector4) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.writeWideString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeWideString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.writeWideStrings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeWideStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.DataSection.writewriteVector4sBlob

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writewriteVector4sBlob(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector4]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.DataSection"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Localization and Text

### items.components.supply_slots_components.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.Dict"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.EQUIPMENT_TYPES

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

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.EpicEquipmentSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "FL_AVATAR_TAGS", 
    "JOINING_TAGS", 
    "_checkSlotCompatibility", 
    "fromEquipmentSlot"
  ], 
  "bases": [
    "WeakMixin.WeakMixin"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.EpicEquipmentSlot._checkSlotCompatibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.EpicEquipmentSlot"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.EpicEquipmentSlot.fromEquipmentSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, equipmentSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.EpicEquipmentSlot"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.EquipmentSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_checkSlotCompatibility", 
    "_readMeta", 
    "equipmentType", 
    "getSubType", 
    "itemType"
  ], 
  "bases": [
    "items.components.supply_slots_components.SupplySlot"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.EquipmentSlot._checkSlotCompatibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.EquipmentSlot"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.EquipmentSlot._readMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, metaSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.EquipmentSlot"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.EquipmentSlot.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.EquipmentSlot"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.ITEM_TYPES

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

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.NONE_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.OptionalDeviceSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "itemType"
  ], 
  "bases": [
    "items.components.supply_slots_components.SupplySlot"
  ]
}

### items.components.supply_slots_components.ResMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### items.components.supply_slots_components.ResMgr.addToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ftPath, xml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.ResMgr"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### items.components.supply_slots_components.ResMgr.findFirstPathOccurrence

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.ResMgr"
}

**Additional Topics:** Entities and Components, File System and Packages, User Interface, Resources and Configuration

### items.components.supply_slots_components.ResMgr.isInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.ResMgr"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### items.components.supply_slots_components.ResMgr.openSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.ResMgr"
}

**Additional Topics:** Resources and Configuration, Entities and Components, File System and Packages, User Interface

### items.components.supply_slots_components.ResMgr.purge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.ResMgr"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### items.components.supply_slots_components.Set

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.Set._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.Set"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.ShellSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "itemType"
  ], 
  "bases": [
    "items.components.supply_slots_components.SupplySlot"
  ]
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface

### items.components.supply_slots_components.SlotCategories

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics

### items.components.supply_slots_components.SupplySlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_checkSlotCompatibility", 
    "_readMeta", 
    "checkSlotCompatibility", 
    "getSubType", 
    "initSlot", 
    "itemType", 
    "makeCompactDescr", 
    "parseCompactDescr", 
    "readFromSection", 
    "slotID", 
    "tags"
  ], 
  "bases": [
    "items.components.supply_slot_categories.CategoriesHolder"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.SupplySlot._checkSlotCompatibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.SupplySlot"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.SupplySlot._readMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, metaSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.SupplySlot"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.SupplySlot.checkSlotCompatibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.SupplySlot"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.SupplySlot.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.SupplySlot"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.SupplySlot.initSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slotSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.SupplySlot"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.SupplySlot.makeCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemTypeID, idxWithinItemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.SupplySlot"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.SupplySlot.parseCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.SupplySlot"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.SupplySlot.readFromSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.SupplySlot"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### items.components.supply_slots_components.SupplySlotsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SupplySlotsCache__categories", 
    "_SupplySlotsCache__slotDescrs", 
    "categories", 
    "getSlotDescr", 
    "getSlotDescrsByTags", 
    "readCacheFromFile", 
    "slotDescrs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.SupplySlotsCache.categories

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.supply_slots_components.SupplySlotsCache"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.SupplySlotsCache.getSlotDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.SupplySlotsCache"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.SupplySlotsCache.getSlotDescrsByTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.SupplySlotsCache"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.SupplySlotsCache.readCacheFromFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlPath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.SupplySlotsCache"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.SupplySlotsCache.slotDescrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.supply_slots_components.SupplySlotsCache"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.Tuple"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.Type

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.Type._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.supply_slots_components.Type"
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.WeakMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.getItemByCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.getSlotByItemTypeName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.importClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (classPath, defaultMod)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.makeIntCompactDescrByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeName, nationID, itemID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.parseIntCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### items.components.supply_slots_components.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components

## Relationships

- items.components.supply_slots_components.EquipmentSlot - **INHERITS** -> items.components.supply_slots_components.SupplySlot (Runtime class __bases__)
- items.components.supply_slots_components.EquipmentSlot - **DECLARES_METHOD** -> items.components.supply_slots_components.EquipmentSlot.getSubType (Runtime class dictionary)
- items.components.supply_slots_components.EquipmentSlot - **DECLARES_METHOD** -> items.components.supply_slots_components.EquipmentSlot._checkSlotCompatibility (Runtime class dictionary)
- items.components.supply_slots_components.EquipmentSlot - **DECLARES_METHOD** -> items.components.supply_slots_components.EquipmentSlot._readMeta (Runtime class dictionary)
- items.components.supply_slots_components.EpicEquipmentSlot - **INHERITS** -> WeakMixin.WeakMixin (Runtime class __bases__)
- items.components.supply_slots_components.EpicEquipmentSlot - **DECLARES_METHOD** -> items.components.supply_slots_components.EpicEquipmentSlot._checkSlotCompatibility (Runtime class dictionary)
- items.components.supply_slots_components.EpicEquipmentSlot - **DECLARES_METHOD** -> items.components.supply_slots_components.EpicEquipmentSlot.fromEquipmentSlot (Runtime class dictionary)
- items.components.supply_slots_components.WeakMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.supply_slots_components - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- items.components.supply_slots_components.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.components.supply_slots_components.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- items.components.supply_slots_components.Dict - **DECLARES_METHOD** -> items.components.supply_slots_components.Dict._gorg (Runtime class dictionary)
- items.components.supply_slots_components.ResMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.supply_slots_components.ResMgr - **DECLARES_METHOD** -> items.components.supply_slots_components.ResMgr.isInCache (Runtime class dictionary)
- items.components.supply_slots_components.ResMgr - **DECLARES_METHOD** -> items.components.supply_slots_components.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- items.components.supply_slots_components.ResMgr - **DECLARES_METHOD** -> items.components.supply_slots_components.ResMgr.openSection (Runtime class dictionary)
- items.components.supply_slots_components.ResMgr - **DECLARES_METHOD** -> items.components.supply_slots_components.ResMgr.purge (Runtime class dictionary)
- items.components.supply_slots_components.ResMgr - **DECLARES_METHOD** -> items.components.supply_slots_components.ResMgr.addToCache (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlot - **INHERITS** -> items.components.supply_slot_categories.CategoriesHolder (Runtime class __bases__)
- items.components.supply_slots_components.SupplySlot - **DECLARES_METHOD** -> items.components.supply_slots_components.SupplySlot.initSlot (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlot - **DECLARES_METHOD** -> items.components.supply_slots_components.SupplySlot.getSubType (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlot - **DECLARES_METHOD** -> items.components.supply_slots_components.SupplySlot.makeCompactDescr (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlot - **DECLARES_METHOD** -> items.components.supply_slots_components.SupplySlot._checkSlotCompatibility (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlot - **DECLARES_METHOD** -> items.components.supply_slots_components.SupplySlot.readFromSection (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlot - **DECLARES_METHOD** -> items.components.supply_slots_components.SupplySlot._readMeta (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlot - **DECLARES_METHOD** -> items.components.supply_slots_components.SupplySlot.checkSlotCompatibility (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlot - **DECLARES_METHOD** -> items.components.supply_slots_components.SupplySlot.parseCompactDescr (Runtime class dictionary)
- items.components.supply_slots_components.OptionalDeviceSlot - **INHERITS** -> items.components.supply_slots_components.SupplySlot (Runtime class __bases__)
- items.components.supply_slots_components.BasicItem - **INHERITS** -> items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.components.supply_slots_components.BasicItem - **DECLARES_PROPERTY** -> items.components.supply_slots_components.BasicItem.itemTypeName (Runtime property descriptor)
- items.components.supply_slots_components.BasicItem - **DECLARES_PROPERTY** -> items.components.supply_slots_components.BasicItem.description (Runtime property descriptor)
- items.components.supply_slots_components.BasicItem - **DECLARES_PROPERTY** -> items.components.supply_slots_components.BasicItem.shortUserString (Runtime property descriptor)
- items.components.supply_slots_components.BasicItem - **DECLARES_METHOD** -> items.components.supply_slots_components.BasicItem._getDescription (Runtime class dictionary)
- items.components.supply_slots_components.BasicItem - **DECLARES_PROPERTY** -> items.components.supply_slots_components.BasicItem.longDescriptionSpecial (Runtime property descriptor)
- items.components.supply_slots_components.BasicItem - **DECLARES_PROPERTY** -> items.components.supply_slots_components.BasicItem.userString (Runtime property descriptor)
- items.components.supply_slots_components.BasicItem - **DECLARES_PROPERTY** -> items.components.supply_slots_components.BasicItem.shortDescriptionSpecial (Runtime property descriptor)
- items.components.supply_slots_components.BasicItem - **DECLARES_METHOD** -> items.components.supply_slots_components.BasicItem.copy (Runtime class dictionary)
- items.components.supply_slots_components.Set - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- items.components.supply_slots_components.Set - **INHERITS** -> typing.MutableSet (Runtime class __bases__)
- items.components.supply_slots_components.Set - **DECLARES_METHOD** -> items.components.supply_slots_components.Set._gorg (Runtime class dictionary)
- items.components.supply_slots_components.SlotCategories - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.supply_slots_components.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.supply_slots_components.Tuple - **DECLARES_METHOD** -> items.components.supply_slots_components.Tuple._gorg (Runtime class dictionary)
- items.components.supply_slots_components.Type - **INHERITS** -> typing.Generic (Runtime class __bases__)
- items.components.supply_slots_components.Type - **DECLARES_METHOD** -> items.components.supply_slots_components.Type._gorg (Runtime class dictionary)
- items.components.supply_slots_components - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- items.components.supply_slots_components.DataSection - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- items.components.supply_slots_components.DataSection - **DECLARES_PROPERTY** -> items.components.supply_slots_components.DataSection.asMatrix (Runtime property descriptor)
- items.components.supply_slots_components.DataSection - **DECLARES_PROPERTY** -> items.components.supply_slots_components.DataSection.asBlob (Runtime property descriptor)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.writeVector2s (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.writeString (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.copyToZip (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.writeWideStrings (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.readVector3 (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.writeInt64 (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.childName (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.getFirstIndex (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.has_key (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.readWideString (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_PROPERTY** -> items.components.supply_slots_components.DataSection.asString (Runtime property descriptor)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.readMatrix (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.write (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_PROPERTY** -> items.components.supply_slots_components.DataSection.asVector4 (Runtime property descriptor)
- items.components.supply_slots_components.DataSection - **DECLARES_PROPERTY** -> items.components.supply_slots_components.DataSection.asFloat (Runtime property descriptor)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.readVector4s (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.readFloat (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.readInt64 (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.writeMatrix (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.cleanName (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.writeBool (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.readInt (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.readWideStrings (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.writeVector3 (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_PROPERTY** -> items.components.supply_slots_components.DataSection.asVector2 (Runtime property descriptor)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.readBlob (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.writeFloats (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.writeVector4 (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.readBool (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.readFloats (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.createSection (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.readStrings (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_PROPERTY** -> items.components.supply_slots_components.DataSection.asVector3 (Runtime property descriptor)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.parentSection (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_PROPERTY** -> items.components.supply_slots_components.DataSection.asWideString (Runtime property descriptor)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.writeVector3s (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_PROPERTY** -> items.components.supply_slots_components.DataSection.name (Runtime property descriptor)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.keys (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.readVector4 (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.readVector2 (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_PROPERTY** -> items.components.supply_slots_components.DataSection.isAttribute (Runtime property descriptor)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.writeStrings (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.readInts (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.insertSection (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.createSectionFromString (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.copy (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.readString (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_PROPERTY** -> items.components.supply_slots_components.DataSection.asBinary (Runtime property descriptor)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.child (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.save (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_PROPERTY** -> items.components.supply_slots_components.DataSection.asBool (Runtime property descriptor)
- items.components.supply_slots_components.DataSection - **DECLARES_PROPERTY** -> items.components.supply_slots_components.DataSection.asInt64 (Runtime property descriptor)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.deleteSection (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.items (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.isNameClean (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.writeWideString (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.rootSection (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.writeBlob (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.writeVector2 (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.writewriteVector4sBlob (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.values (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.writeFloat (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.writeInt (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_PROPERTY** -> items.components.supply_slots_components.DataSection.references (Runtime property descriptor)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.readVector3s (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.writeInts (Runtime class dictionary)
- items.components.supply_slots_components.DataSection - **DECLARES_PROPERTY** -> items.components.supply_slots_components.DataSection.asInt (Runtime property descriptor)
- items.components.supply_slots_components.DataSection - **DECLARES_METHOD** -> items.components.supply_slots_components.DataSection.readVector2s (Runtime class dictionary)
- items.components.supply_slots_components - **EXPOSES_RUNTIME_INSTANCE** -> items.EQUIPMENT_TYPES (Instance found in module global namespace)
- items.components.supply_slots_components.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- items.components.supply_slots_components.SupplySlotsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.supply_slots_components.SupplySlotsCache - **DECLARES_PROPERTY** -> items.components.supply_slots_components.SupplySlotsCache.slotDescrs (Runtime property descriptor)
- items.components.supply_slots_components.SupplySlotsCache - **DECLARES_METHOD** -> items.components.supply_slots_components.SupplySlotsCache.readCacheFromFile (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlotsCache - **DECLARES_METHOD** -> items.components.supply_slots_components.SupplySlotsCache.getSlotDescr (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlotsCache - **DECLARES_METHOD** -> items.components.supply_slots_components.SupplySlotsCache.getSlotDescrsByTags (Runtime class dictionary)
- items.components.supply_slots_components.SupplySlotsCache - **DECLARES_PROPERTY** -> items.components.supply_slots_components.SupplySlotsCache.categories (Runtime property descriptor)
- items.components.supply_slots_components.ShellSlot - **INHERITS** -> items.components.supply_slots_components.SupplySlot (Runtime class __bases__)
- items.components.supply_slots_components.CategoriesHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.supply_slots_components.CategoriesHolder - **DECLARES_METHOD** -> items.components.supply_slots_components.CategoriesHolder.checkIntersection (Runtime class dictionary)