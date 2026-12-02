# gui.doc_loaders.battle_royale_settings_loader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/gui.doc_loaders.battle_royale_settings_loader
- **Objects:** 166
- **Updated:** 2026-12-02 11:04:58

## Objects

### gui.doc_loaders.battle_royale_settings_loader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/doc_loaders/battle_royale_settings_loader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "DataSection", 
    "ModuleData", 
    "ParamTypes", 
    "R", 
    "VehicleProperties", 
    "_AirdropSettings", 
    "_BATTLE_ROYALE_CONFIG_XML_PATH", 
    "_BATTLE_ROYALE_SETTINGS", 
    "_BRSettings", 
    "_MarkerLifetimeSettings", 
    "_PriorityParameter", 
    "_RadarSettings", 
    "_SoundsSettings", 
    "_SpawnSettings", 
    "_TechTreeSettings", 
    "_getModuleText", 
    "_logger", 
    "_readBattleRoyaleSettings", 
    "_readConstModuleParams", 
    "_readMarkerSettings", 
    "_readModuleParams", 
    "_readRadarSettings", 
    "_readSoundSettings", 
    "_readSpawnSettings", 
    "_readTechTreeSettings", 
    "_readVehicleProperties", 
    "absolute_import", 
    "backport", 
    "getBattleRoyaleSettings", 
    "getTreeModuleHeader", 
    "getTreeModuleIcon", 
    "getTreeModuleSettings", 
    "getTreeVehicleParams", 
    "getVehicleProperties", 
    "logging", 
    "namedtuple", 
    "reloadBattleRoyaleSettings", 
    "resource_helper", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.DataSection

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asBinary

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asBlob

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asBool

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asFloat

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asInt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asInt64

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asVector2

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asVector3

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asVector4

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.doc_loaders.battle_royale_settings_loader.DataSection.asWideString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.doc_loaders.battle_royale_settings_loader.DataSection.child

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

child(self: ResMgr.DataSection, arg0: int) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.childName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

childName(self: ResMgr.DataSection, arg0: int) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.cleanName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cleanName(self: ResMgr.DataSection) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

copy(self: ResMgr.DataSection, arg0: ResMgr.DataSection) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.copyToZip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

copyToZip(self: ResMgr.DataSection) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.createSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

createSection(self: ResMgr.DataSection, arg0: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.createSectionFromString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

createSectionFromString(self: ResMgr.DataSection, arg0: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.deleteSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

deleteSection(self: ResMgr.DataSection, arg0: Union[unicode, ResMgr.DataSection]) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.getFirstIndex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getFirstIndex(self: ResMgr.DataSection, arg0: unicode) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.has_key

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

has_key(self: ResMgr.DataSection, arg0: unicode) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.insertSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

insertSection(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.isAttribute

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.isNameClean

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isNameClean(self: ResMgr.DataSection) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

items(self: ResMgr.DataSection) -> list

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

keys(self: ResMgr.DataSection) -> list

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.doc_loaders.battle_royale_settings_loader.DataSection.parentSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

parentSection(self: ResMgr.DataSection) -> ResMgr.DataSection

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readBlob

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readBlob(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readBool

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readBool(self: ResMgr.DataSection, path: unicode, default: Optional[bool] = None) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readFloat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readFloat(self: ResMgr.DataSection, path: unicode, default: Optional[float] = None) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readFloats

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readFloats(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readInt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readInt(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readInt64

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readInt64(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readInts

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readInts(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readMatrix(self: ResMgr.DataSection, path: unicode, default: Optional[Matrix] = None) -> Matrix

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> str

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readStrings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector2

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector2(self: ResMgr.DataSection, path: unicode, default: Optional[Vector2] = None) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector2s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector2s(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector3

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector3(self: ResMgr.DataSection, path: unicode, default: Optional[Vector3] = None) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector3s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector3s(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector4

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector4(self: ResMgr.DataSection, path: unicode, default: Optional[Vector4] = None) -> Vector4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector4s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector4s(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readWideString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readWideString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.readWideStrings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readWideStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.references

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.doc_loaders.battle_royale_settings_loader.DataSection.rootSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

rootSection(self: ResMgr.DataSection) -> ResMgr.DataSection

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.save

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

save(self: ResMgr.DataSection, path: unicode = u'') -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

values(self: ResMgr.DataSection) -> list

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.write

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

write(self: ResMgr.DataSection, arg0: unicode, arg1: Union[unicode, unicode, int, int, float, Vector2, Vector3, Vector4, Matrix, bool]) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeBlob

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeBlob(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeBool

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeBool(self: ResMgr.DataSection, arg0: unicode, arg1: bool) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeFloat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeFloat(self: ResMgr.DataSection, arg0: unicode, arg1: float) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeFloats

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeFloats(self: ResMgr.DataSection, arg0: unicode, arg1: List[float]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeInt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeInt(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeInt64

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeInt64(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeInts

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeInts(self: ResMgr.DataSection, arg0: unicode, arg1: List[int]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeMatrix(self: ResMgr.DataSection, arg0: unicode, arg1: Matrix) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeStrings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeVector2

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector2(self: ResMgr.DataSection, arg0: unicode, arg1: Vector2) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeVector2s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector2s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector2]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeVector3

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector3(self: ResMgr.DataSection, arg0: unicode, arg1: Vector3) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeVector3s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector3s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector3]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeVector4

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector4(self: ResMgr.DataSection, arg0: unicode, arg1: Vector4) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeWideString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeWideString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writeWideStrings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeWideStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.DataSection.writewriteVector4sBlob

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writewriteVector4sBlob(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector4]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.doc_loaders.battle_royale_settings_loader.ModuleData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ModuleData(titleText, icon, deltaParams, priorityParams, params, constParams)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "constParams", 
    "deltaParams", 
    "icon", 
    "params", 
    "priorityParams", 
    "titleText"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.doc_loaders.battle_royale_settings_loader.ModuleData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.ModuleData"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.ModuleData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ModuleData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.ModuleData"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.ModuleData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ModuleData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.ModuleData"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.ModuleData.constParams

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.ModuleData"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.ModuleData.deltaParams

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.ModuleData"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.ModuleData.icon

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.ModuleData"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.ModuleData.params

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.ModuleData"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.ModuleData.priorityParams

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.ModuleData"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.ModuleData.titleText

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.ModuleData"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.doc_loaders.battle_royale_settings_loader.ParamTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CONST", 
    "DELTA", 
    "SIMPLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.R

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

### gui.doc_loaders.battle_royale_settings_loader.VehicleProperties

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleProperties(difficulty, survivability, mobility, damage, spotting)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "damage", 
    "difficulty", 
    "mobility", 
    "spotting", 
    "survivability"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Detection and Visibility, Equipment and Consumables

### gui.doc_loaders.battle_royale_settings_loader.VehicleProperties._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.VehicleProperties"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.VehicleProperties._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehicleProperties object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.VehicleProperties"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.VehicleProperties._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehicleProperties object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.VehicleProperties"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.VehicleProperties.damage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.VehicleProperties"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.VehicleProperties.difficulty

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.VehicleProperties"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.VehicleProperties.mobility

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.VehicleProperties"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.VehicleProperties.spotting

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.VehicleProperties"
}

**Additional Topics:** Battle Logic, Crew and Skills, Detection and Visibility, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.VehicleProperties.survivability

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader.VehicleProperties"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._AirdropSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_AirdropSettings(marker,)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "marker"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.doc_loaders.battle_royale_settings_loader._AirdropSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._AirdropSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._AirdropSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _AirdropSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._AirdropSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._AirdropSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _AirdropSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._AirdropSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._AirdropSettings.marker

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._AirdropSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.doc_loaders.battle_royale_settings_loader._BATTLE_ROYALE_CONFIG_XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/battle_royale_settings.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, File System and Packages

### gui.doc_loaders.battle_royale_settings_loader._BATTLE_ROYALE_SETTINGS

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._BRSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_BRSettings(radar, detector, spawn, techTree, vehicleProperties, upgradeAttentionTime, observerBotMarkersVisibilityDistance, sounds)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "detector", 
    "observerBotMarkersVisibilityDistance", 
    "radar", 
    "sounds", 
    "spawn", 
    "techTree", 
    "upgradeAttentionTime", 
    "vehicleProperties"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Detection and Visibility, Sound and Audio, Battle Logic, Client-Server Communication, Crew and Skills

### gui.doc_loaders.battle_royale_settings_loader._BRSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._BRSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _BRSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._BRSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _BRSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._BRSettings.detector

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Detection and Visibility, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._BRSettings.observerBotMarkersVisibilityDistance

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Detection and Visibility, Equipment and Consumables

### gui.doc_loaders.battle_royale_settings_loader._BRSettings.radar

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._BRSettings.sounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._BRSettings.spawn

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._BRSettings.techTree

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._BRSettings.upgradeAttentionTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._BRSettings.vehicleProperties

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._BRSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_MarkerLifetimeSettings(fadeIn, fadeOut, lifeTime)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "fadeIn", 
    "fadeOut", 
    "lifeTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _MarkerLifetimeSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _MarkerLifetimeSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings.fadeIn

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings.fadeOut

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings.lifeTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.doc_loaders.battle_royale_settings_loader._PriorityParameter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PriorityParameter(name, type)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._PriorityParameter._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._PriorityParameter"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._PriorityParameter._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PriorityParameter object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._PriorityParameter"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._PriorityParameter._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PriorityParameter object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._PriorityParameter"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._PriorityParameter.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._PriorityParameter"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._PriorityParameter.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._PriorityParameter"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._RadarSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_RadarSettings(marker,)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "marker"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.doc_loaders.battle_royale_settings_loader._RadarSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._RadarSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._RadarSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _RadarSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._RadarSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._RadarSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _RadarSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._RadarSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._RadarSettings.marker

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._RadarSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.doc_loaders.battle_royale_settings_loader._SoundsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_SoundsSettings(finalEnemiesCount, middleAverageLevel)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "finalEnemiesCount", 
    "middleAverageLevel"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._SoundsSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._SoundsSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._SoundsSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _SoundsSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._SoundsSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._SoundsSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _SoundsSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._SoundsSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._SoundsSettings.finalEnemiesCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._SoundsSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._SoundsSettings.middleAverageLevel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._SoundsSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._SpawnSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_SpawnSettings(selectEndingSoonTime,)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "selectEndingSoonTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._SpawnSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._SpawnSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._SpawnSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _SpawnSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._SpawnSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._SpawnSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _SpawnSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._SpawnSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._SpawnSettings.selectEndingSoonTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._SpawnSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_TechTreeSettings(modules, vehicleParams)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "modules", 
    "vehicleParams"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _TechTreeSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _TechTreeSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings.modules

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings.vehicleParams

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._getModuleText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (txtPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.doc_loaders.battle_royale_settings_loader._logger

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

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.doc_loaders.battle_royale_settings_loader._readBattleRoyaleSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._readConstModuleParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, priorityParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._readMarkerSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.doc_loaders.battle_royale_settings_loader._readModuleParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, priorityParams, paramTypes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._readRadarSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._readSoundSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._readSpawnSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._readTechTreeSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader._readVehicleProperties

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.getBattleRoyaleSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.getTreeModuleHeader

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vModule)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.getTreeModuleIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vModule)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.getTreeModuleSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vModule)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.getTreeVehicleParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.getVehicleProperties

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.doc_loaders.battle_royale_settings_loader.reloadBattleRoyaleSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

## Relationships

- gui.doc_loaders.battle_royale_settings_loader._SpawnSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader._SpawnSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._SpawnSettings._make (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._SpawnSettings - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader._SpawnSettings.selectEndingSoonTime (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._SpawnSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._SpawnSettings._replace (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._SpawnSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._SpawnSettings._asdict (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.ModuleData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader.ModuleData - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.ModuleData._make (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.ModuleData - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.ModuleData._replace (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.ModuleData - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.ModuleData._asdict (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.ModuleData - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.ModuleData.constParams (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.ModuleData - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.ModuleData.titleText (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.ModuleData - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.ModuleData.icon (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.ModuleData - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.ModuleData.params (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.ModuleData - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.ModuleData.priorityParams (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.ModuleData - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.ModuleData.deltaParams (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.doc_loaders.battle_royale_settings_loader._PriorityParameter - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader._PriorityParameter - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader._PriorityParameter.name (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._PriorityParameter - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._PriorityParameter._make (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._PriorityParameter - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._PriorityParameter._replace (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._PriorityParameter - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._PriorityParameter._asdict (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._PriorityParameter - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader._PriorityParameter.type (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._SoundsSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader._SoundsSettings - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader._SoundsSettings.finalEnemiesCount (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._SoundsSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._SoundsSettings._make (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._SoundsSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._SoundsSettings._replace (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._SoundsSettings - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader._SoundsSettings.middleAverageLevel (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._SoundsSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._SoundsSettings._asdict (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.ParamTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.doc_loaders.battle_royale_settings_loader.VehicleProperties - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader.VehicleProperties - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.VehicleProperties.mobility (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.VehicleProperties - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.VehicleProperties._make (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.VehicleProperties - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.VehicleProperties.difficulty (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.VehicleProperties - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.VehicleProperties._asdict (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.VehicleProperties - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.VehicleProperties._replace (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.VehicleProperties - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.VehicleProperties.damage (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.VehicleProperties - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.VehicleProperties.survivability (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.VehicleProperties - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.VehicleProperties.spotting (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings._make (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings.modules (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings.vehicleParams (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings._replace (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._TechTreeSettings._asdict (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._AirdropSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader._AirdropSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._AirdropSettings._make (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._AirdropSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._AirdropSettings._replace (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._AirdropSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._AirdropSettings._asdict (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._AirdropSettings - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader._AirdropSettings.marker (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.asMatrix (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.asBlob (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.writeVector2s (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.writeString (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.copyToZip (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.writeWideStrings (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector3 (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.writeInt64 (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.childName (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.getFirstIndex (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.has_key (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.readWideString (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.asString (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.readMatrix (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.write (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.asVector4 (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.asFloat (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector4s (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.readFloat (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.readInt64 (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.writeMatrix (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.cleanName (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.writeBool (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.readInt (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.readWideStrings (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.writeVector3 (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.asVector2 (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.readBlob (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.writeFloats (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.writeVector4 (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.readBool (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.readFloats (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.createSection (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.readStrings (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.asVector3 (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.parentSection (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.asWideString (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.writeVector3s (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.name (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.keys (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector4 (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector2 (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.isAttribute (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.writeStrings (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.readInts (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.insertSection (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.createSectionFromString (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.copy (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.readString (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.asBinary (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.child (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.save (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.asBool (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.asInt64 (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.deleteSection (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.items (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.isNameClean (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.writeWideString (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.rootSection (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.writeBlob (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.writeVector2 (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.writewriteVector4sBlob (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.values (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.writeFloat (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.writeInt (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.references (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector3s (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.writeInts (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.asInt (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader.DataSection - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader.DataSection.readVector2s (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.doc_loaders.battle_royale_settings_loader - **IMPORTS** -> resource_helper (Runtime module namespace reference)
- gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings._make (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings.fadeOut (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings._replace (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings._asdict (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings.lifeTime (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader._MarkerLifetimeSettings.fadeIn (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader._BRSettings.spawn (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._BRSettings._make (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader._BRSettings.observerBotMarkersVisibilityDistance (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader._BRSettings.radar (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._BRSettings._asdict (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader._BRSettings.sounds (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._BRSettings._replace (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader._BRSettings.techTree (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader._BRSettings.vehicleProperties (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader._BRSettings.detector (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._BRSettings - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader._BRSettings.upgradeAttentionTime (Runtime property descriptor)
- gui.doc_loaders.battle_royale_settings_loader._RadarSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.doc_loaders.battle_royale_settings_loader._RadarSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._RadarSettings._make (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._RadarSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._RadarSettings._replace (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._RadarSettings - **DECLARES_METHOD** -> gui.doc_loaders.battle_royale_settings_loader._RadarSettings._asdict (Runtime class dictionary)
- gui.doc_loaders.battle_royale_settings_loader._RadarSettings - **DECLARES_PROPERTY** -> gui.doc_loaders.battle_royale_settings_loader._RadarSettings.marker (Runtime property descriptor)