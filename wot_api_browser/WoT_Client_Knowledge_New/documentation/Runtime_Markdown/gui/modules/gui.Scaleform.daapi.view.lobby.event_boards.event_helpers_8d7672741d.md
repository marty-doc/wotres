# gui.Scaleform.daapi.view.lobby.event_boards.event_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.event_boards.event_helpers
- **Objects:** 350
- **Updated:** 2026-12-02 11:01:21

## Objects

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BONUS_PRIORITY", 
    "BufferedIOBase", 
    "CustomXMLGenerator", 
    "DataSection", 
    "EVENTBOARDS_ALIASES", 
    "EVENT_BOARDS", 
    "EVENT_DATE_TYPE", 
    "EventHeader", 
    "EventInfo", 
    "GUI_NATIONS", 
    "IConnectionManager", 
    "IItemsCache", 
    "ILobbyContext", 
    "LEVELS_RANGE", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "MAX_VEHICLE_LEVEL", 
    "MENU", 
    "MIN_VEHICLE_LEVEL", 
    "NationNames", 
    "ONE_MINUTE", 
    "RES_ICONS", 
    "TOOLTIPS", 
    "TextIOWrapper", 
    "VEHICLE_CLASS_NAME", 
    "WOODEN_RIBBON", 
    "_BattleTypeCondition", 
    "_Condition", 
    "_EventTypeTask", 
    "_ObjectiveTask", 
    "_PrimeTimeCondition", 
    "_SelectionTask", 
    "_Task", 
    "_TopLeaderboard", 
    "_VehiclesCondition", 
    "_cm", 
    "_es", 
    "_et", 
    "_ms", 
    "_op", 
    "_psr", 
    "_readEventBoardsRewards", 
    "absolute_import", 
    "backport", 
    "checkEventExist", 
    "convertRewardsDictToBonusObjects", 
    "dependency", 
    "event_boards_timer", 
    "formatAllertTextWithIcon", 
    "formatAttentionTextWithIcon", 
    "formatErrorTextWithIcon", 
    "formatOkTextWithIcon", 
    "formatTimeAndDate", 
    "formatTimeToEnd", 
    "formatUpdateTime", 
    "formatVehicleNameWithTypeIcon", 
    "getEventBoardsBonusObj", 
    "getLevelBackgroundIcon", 
    "getNationBigFlagIcon", 
    "getNationEmblemIcon", 
    "getNationText", 
    "icons", 
    "int2roman", 
    "lrange", 
    "makeCantJoinReasonTextVO", 
    "makeParameterTooltipVO", 
    "makePrimeTimesTooltipVO", 
    "makeTooltip", 
    "readBonusSection", 
    "text_styles", 
    "timeEndStyle", 
    "unicode", 
    "vehicleTypeText", 
    "viewitems", 
    "wraps", 
    "xmltodict"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.BufferedIOBase

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Base class for buffered IO objects.

The main difference with RawIOBase is that the read() method
supports omitting the size argument, and does not have a default
implementation that defers to readinto().

In addition, read(), readinto() and write() may raise
BlockingIOError if the underlying raw stream is in non-blocking
mode and not ready; unlike their raw counterparts, they will never
return None.

A typical implementation should not inherit from a RawIOBase
implementation, but wrap one.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "_io._BufferedIOBase", 
    "io.IOBase"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.CustomXMLGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "startDocument"
  ], 
  "bases": [
    "xml.sax.saxutils.XMLGenerator"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.CustomXMLGenerator.startDocument

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.CustomXMLGenerator"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection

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

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asBinary

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asBlob

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asBool

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asFloat

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asInt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asInt64

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asVector2

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asVector3

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asVector4

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asWideString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.child

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

child(self: ResMgr.DataSection, arg0: int) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.childName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

childName(self: ResMgr.DataSection, arg0: int) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.cleanName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cleanName(self: ResMgr.DataSection) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

copy(self: ResMgr.DataSection, arg0: ResMgr.DataSection) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.copyToZip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

copyToZip(self: ResMgr.DataSection) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.createSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

createSection(self: ResMgr.DataSection, arg0: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.createSectionFromString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

createSectionFromString(self: ResMgr.DataSection, arg0: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.deleteSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

deleteSection(self: ResMgr.DataSection, arg0: Union[unicode, ResMgr.DataSection]) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.getFirstIndex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getFirstIndex(self: ResMgr.DataSection, arg0: unicode) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.has_key

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

has_key(self: ResMgr.DataSection, arg0: unicode) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.insertSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

insertSection(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.isAttribute

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.isNameClean

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isNameClean(self: ResMgr.DataSection) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

items(self: ResMgr.DataSection) -> list

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

keys(self: ResMgr.DataSection) -> list

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.parentSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

parentSection(self: ResMgr.DataSection) -> ResMgr.DataSection

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readBlob

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readBlob(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readBool

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readBool(self: ResMgr.DataSection, path: unicode, default: Optional[bool] = None) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readFloat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readFloat(self: ResMgr.DataSection, path: unicode, default: Optional[float] = None) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readFloats

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readFloats(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readInt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readInt(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readInt64

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readInt64(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readInts

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readInts(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readMatrix(self: ResMgr.DataSection, path: unicode, default: Optional[Matrix] = None) -> Matrix

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> str

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readStrings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readVector2

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector2(self: ResMgr.DataSection, path: unicode, default: Optional[Vector2] = None) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readVector2s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector2s(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readVector3

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector3(self: ResMgr.DataSection, path: unicode, default: Optional[Vector3] = None) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readVector3s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector3s(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readVector4

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector4(self: ResMgr.DataSection, path: unicode, default: Optional[Vector4] = None) -> Vector4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readVector4s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector4s(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readWideString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readWideString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readWideStrings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readWideStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.references

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.rootSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

rootSection(self: ResMgr.DataSection) -> ResMgr.DataSection

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.save

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

save(self: ResMgr.DataSection, path: unicode = u'') -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

values(self: ResMgr.DataSection) -> list

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.write

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

write(self: ResMgr.DataSection, arg0: unicode, arg1: Union[unicode, unicode, int, int, float, Vector2, Vector3, Vector4, Matrix, bool]) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeBlob

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeBlob(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeBool

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeBool(self: ResMgr.DataSection, arg0: unicode, arg1: bool) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeFloat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeFloat(self: ResMgr.DataSection, arg0: unicode, arg1: float) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeFloats

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeFloats(self: ResMgr.DataSection, arg0: unicode, arg1: List[float]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeInt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeInt(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeInt64

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeInt64(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeInts

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeInts(self: ResMgr.DataSection, arg0: unicode, arg1: List[int]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeMatrix(self: ResMgr.DataSection, arg0: unicode, arg1: Matrix) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeStrings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeVector2

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector2(self: ResMgr.DataSection, arg0: unicode, arg1: Vector2) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeVector2s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector2s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector2]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeVector3

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector3(self: ResMgr.DataSection, arg0: unicode, arg1: Vector3) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeVector3s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector3s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector3]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeVector4

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector4(self: ResMgr.DataSection, arg0: unicode, arg1: Vector4) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeWideString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeWideString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeWideStrings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeWideStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writewriteVector4sBlob

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writewriteVector4sBlob(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector4]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENTBOARDS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AWARD_STRIPE_RENDERER", 
    "BASE_PLAYER_AWARD_RENDERER", 
    "BASE_PLAYER_BATTLE_RENDERER", 
    "EVENTBOARDS_AWARD_RENDERER_ALIAS", 
    "EVENTBOARDS_DETAILS_AWARDS_ALIAS", 
    "EVENTBOARDS_DETAILS_AWARDS_LINKAGE", 
    "EVENTBOARDS_DETAILS_AWARDS_VIEW", 
    "EVENTBOARDS_DETAILS_BATTLE_ALIAS", 
    "EVENTBOARDS_DETAILS_BATTLE_LINKAGE", 
    "EVENTBOARDS_DETAILS_BATTLE_VIEW", 
    "EVENTBOARDS_DETAILS_BROWSER_ALIAS", 
    "EVENTBOARDS_DETAILS_BROWSER_LINKAGE", 
    "EVENTBOARDS_DETAILS_BROWSER_VIEW", 
    "EVENTBOARDS_DETAILS_CONTAINER_VIEW", 
    "EVENTBOARDS_DETAILS_VEHICLES_ALIAS", 
    "EVENTBOARDS_DETAILS_VEHICLES_LINKAGE", 
    "EVENTBOARDS_DETAILS_VEHICLES_VIEW", 
    "RESULT_FILTER_POPOVER_ALIAS", 
    "RESULT_FILTER_POPOVER_VEHICLES_ALIAS", 
    "TOP_PLAYER_AWARD_RENDERER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 275, 
  "attribute_names": [
    "AWARDS_CLASS_AT_SPG", 
    "AWARDS_CLASS_HEAVYTANK", 
    "AWARDS_CLASS_LIGHTTANK", 
    "AWARDS_CLASS_MEDIUMTANK", 
    "AWARDS_CLASS_SPG", 
    "AWARDS_LEVEL", 
    "AWARDS_NATION_CHINA", 
    "AWARDS_NATION_CZECH", 
    "AWARDS_NATION_FRANCE", 
    "AWARDS_NATION_GERMANY", 
    "AWARDS_NATION_JAPAN", 
    "AWARDS_NATION_POLAND", 
    "AWARDS_NATION_SWEDEN", 
    "AWARDS_NATION_UK", 
    "AWARDS_NATION_USA", 
    "AWARDS_NATION_USSR", 
    "AWARDS_TOOLTIP_CLASS", 
    "AWARDS_TOOLTIP_LEVEL", 
    "AWARDS_TOOLTIP_NATION", 
    "AWARDS_VEHICLE", 
    "BADGESGROUP_TOOLTIP_HEADER", 
    "BADGE_TOOLTIP_DESCRIPTION", 
    "BLOCK_AWARD", 
    "BLOCK_OBJECTIVE", 
    "BLOCK_TASK", 
    "BUTTON_AWARDS", 
    "BUTTON_AWARDS_TOOLTIP", 
    "BUTTON_REGULATIONS", 
    "BUTTON_REGULATIONS_TOOLTIP", 
    "CONDITION_BATTLETYPE_RANDOM", 
    "CONDITION_BATTLETYPE_RANKED", 
    "CONDITION_BATTLETYPE_SQUADALLOWED", 
    "CONDITION_BATTLETYPE_SQUADNOTALLOWED", 
    "CONDITION_PRIMETIME_ANY", 
    "CONDITION_PRIMETIME_CHOSEN", 
    "CONDITION_VEHICLE_CHOSEN", 
    "CONDITION_VEHICLE_EXIST", 
    "CONDITION_VEHICLE_MISSING", 
    "CONDITION_VEHICLE_SINGLE", 
    "EXCEL_AWARD_TITLE", 
    "EXCEL_BTNCLOSE", 
    "EXCEL_GROUP_TITLE", 
    "EXCEL_HEADER_REASON_BATTLESLEFT", 
    "EXCEL_NODATA", 
    "EXCEL_PARTICIPATE_JOIN", 
    "EXCEL_PARTICIPATE_NOTPARTICIPATED", 
    "EXCEL_SUBHEADER", 
    "HEADER_PARTICIPATE_BUTTON_JOIN", 
    "HEADER_PARTICIPATE_BUTTON_LEAVE", 
    "HEADER_PARTICIPATE_FINISHED", 
    "HEADER_PARTICIPATE_NOTSTARTED", 
    "HEADER_PARTICIPATE_REASON_BYAGE", 
    "HEADER_PARTICIPATE_REASON_CANTJOIN", 
    "HEADER_PARTICIPATE_REASON_LEFTEVENT", 
    "HEADER_PARTICIPATE_STARTED", 
    "HEADER_TIMER", 
    "MAINTENANCE_BODY", 
    "MAINTENANCE_TITLE", 
    "MAINTENANCE_UPDATE", 
    "NOTIFICATION_BUTTONS_DETAILS", 
    "NOTIFICATION_EVENTFINISHED_BODY", 
    "NOTIFICATION_EVENTFINISHED_HEADER", 
    "NOTIFICATION_EVENTJOIN_AFTERSTART_BODY", 
    "NOTIFICATION_EVENTJOIN_AFTERSTART_HEADER", 
    "NOTIFICATION_EVENTJOIN_BEFORESTART_BODY", 
    "NOTIFICATION_EVENTJOIN_BEFORESTART_HEADER", 
    "NOTIFICATION_EVENTJOIN_CONDITIONSFAILED_BODY", 
    "NOTIFICATION_EVENTJOIN_REGISTRATIONDEADLINE_BODY", 
    "NOTIFICATION_EVENTLEAVE_AFTERSTART_BODY", 
    "NOTIFICATION_EVENTLEAVE_AFTERSTART_HEADER", 
    "NOTIFICATION_EVENTLEAVE_BEFORESTART_BODY", 
    "NOTIFICATION_EVENTLEAVE_BEFORESTART_HEADER", 
    "NOTIFICATION_EVENTLEAVE_REGISTRATIONDEADLINE_BODY", 
    "NOTIFICATION_EVENTSTARTED_BODY", 
    "NOTIFICATION_EVENTSTARTED_HEADER", 
    "NOTIFICATION_UNKNOWNERROR_BODY", 
    "ORDERS_TITLE", 
    "POPOVER_BUTTONS_CANCEL", 
    "POPOVER_BUTTONS_RATING", 
    "POPOVER_BUTTONS_SELECT", 
    "POPOVER_NOVEHICLES", 
    "POPOVER_RESETFILTER", 
    "POPOVER_TITLE", 
    "POPOVER_TITLE_VEHICLE", 
    "POPOVER_TOOLTIP_CLASS", 
    "POPOVER_TOOLTIP_LEVEL", 
    "POPOVER_TOOLTIP_NATION", 
    "SERVER_LIST", 
    "SERVER_NOSUITABLE_BODY", 
    "SERVER_NOSUITABLE_HEADER", 
    "SERVER_NOSUITABLE_SERVER", 
    "STATUS_BESTRESULTS_MANY", 
    "STATUS_BESTRESULTS_ONE", 
    "STATUS_CANTJOIN_NOTAVAILABLE", 
    "STATUS_CANTJOIN_REASON_BANNED", 
    "STATUS_CANTJOIN_REASON_BYAGE", 
    "STATUS_CANTJOIN_REASON_BYBATTLESCOUNT", 
    "STATUS_CANTJOIN_REASON_BYWINRATEHIGH", 
    "STATUS_CANTJOIN_REASON_BYWINRATELOW", 
    "STATUS_CANTJOIN_REASON_ENDREGISTRATION", 
    "STATUS_CANTJOIN_REASON_ENDREGISTRATION_TOOLTIP", 
    "STATUS_CANTJOIN_REASON_LEFTEVENT", 
    "STATUS_CANTJOIN_REASON_LEFTEVENT_TOOLTIP", 
    "STATUS_CANTJOIN_REASON_MANY", 
    "STATUS_CANTJOIN_REASON_MORETHANONE", 
    "STATUS_CANTJOIN_REASON_OUTOFRATING", 
    "STATUS_CANTJOIN_REASON_SPECIAL", 
    "STATUS_CANTJOIN_REASON_VEHICLESMISSING", 
    "STATUS_PARTICIPATE_CANTJOIN", 
    "STATUS_PARTICIPATE_NEEDMOREBATTLES", 
    "STATUS_PARTICIPATE_NOTPARTICIPATED", 
    "SUMMARY_AVERAGEDAMAGE", 
    "SUMMARY_AVERAGEDAMAGEASSISTED", 
    "SUMMARY_AVERAGEXP", 
    "SUMMARY_BATTLES", 
    "SUMMARY_DAMAGE", 
    "SUMMARY_DAMAGEASSIST", 
    "SUMMARY_DAMAGEBLOCKED", 
    "SUMMARY_DESCRIPTION_AWARDS_TITLE_AWARD", 
    "SUMMARY_DESCRIPTION_AWARDS_TITLE_GROUP", 
    "SUMMARY_DESCRIPTION_AWARDS_TITLE_POSITION", 
    "SUMMARY_DESCRIPTION_MAX_CLASS", 
    "SUMMARY_DESCRIPTION_MAX_ENUM", 
    "SUMMARY_DESCRIPTION_MAX_LEVEL", 
    "SUMMARY_DESCRIPTION_MAX_NATION", 
    "SUMMARY_DESCRIPTION_MAX_VEHICLE", 
    "SUMMARY_DESCRIPTION_SUMMSEQN_CLASS", 
    "SUMMARY_DESCRIPTION_SUMMSEQN_LEVEL", 
    "SUMMARY_DESCRIPTION_SUMMSEQN_NATION", 
    "SUMMARY_DESCRIPTION_SUMMSEQN_VEHICLE", 
    "SUMMARY_DESCRIPTION_SUMN_CLASS", 
    "SUMMARY_DESCRIPTION_SUMN_ENUM", 
    "SUMMARY_DESCRIPTION_SUMN_LEVEL", 
    "SUMMARY_DESCRIPTION_SUMN_NATION", 
    "SUMMARY_DESCRIPTION_SUMN_VEHICLE", 
    "SUMMARY_DESCRIPTION_SUMSEQN_CLASS", 
    "SUMMARY_DESCRIPTION_SUMSEQN_ENUM", 
    "SUMMARY_DESCRIPTION_SUMSEQN_LEVEL", 
    "SUMMARY_DESCRIPTION_SUMSEQN_NATION", 
    "SUMMARY_DESCRIPTION_SUMSEQN_VEHICLE", 
    "SUMMARY_DESCRIPTION_SUM_CLASS", 
    "SUMMARY_DESCRIPTION_SUM_ENUM", 
    "SUMMARY_DESCRIPTION_SUM_LEVEL", 
    "SUMMARY_DESCRIPTION_SUM_NATION", 
    "SUMMARY_DESCRIPTION_SUM_VEHICLE", 
    "SUMMARY_DESTROYEDVEHICLES", 
    "SUMMARY_FIGHTINSQUAAD", 
    "SUMMARY_FIGHTNOTINSQUAAD", 
    "SUMMARY_ORIGINALXP", 
    "SUMMARY_PARAM_ALL_ENUM", 
    "SUMMARY_PARAM_MAX_DAMAGEASSISTED", 
    "SUMMARY_PARAM_MAX_DAMAGEDEALT", 
    "SUMMARY_PARAM_MAX_ORIGINALXP", 
    "SUMMARY_PARAM_MAX_XP", 
    "SUMMARY_PARAM_SUMALL_DAMAGEASSISTED", 
    "SUMMARY_PARAM_SUMALL_DAMAGEDEALT", 
    "SUMMARY_PARAM_SUMALL_ORIGINALXP", 
    "SUMMARY_PARAM_SUMALL_WINS", 
    "SUMMARY_PARAM_SUMALL_XP", 
    "SUMMARY_PARAM_SUMMSEQN_DAMAGEASSISTED", 
    "SUMMARY_PARAM_SUMMSEQN_DAMAGEDEALT", 
    "SUMMARY_PARAM_SUMMSEQN_ORIGINALXP", 
    "SUMMARY_PARAM_SUMMSEQN_XP", 
    "SUMMARY_PARAM_SUMN_DAMAGEASSISTED", 
    "SUMMARY_PARAM_SUMN_DAMAGEDEALT", 
    "SUMMARY_PARAM_SUMN_ORIGINALXP", 
    "SUMMARY_PARAM_SUMN_XP", 
    "SUMMARY_PARAM_SUMSEQN_DAMAGEASSISTED", 
    "SUMMARY_PARAM_SUMSEQN_DAMAGEDEALT", 
    "SUMMARY_PARAM_SUMSEQN_ORIGINALXP", 
    "SUMMARY_PARAM_SUMSEQN_XP", 
    "SUMMARY_POSITION", 
    "SUMMARY_RESULT_DRAW", 
    "SUMMARY_RESULT_ENUM", 
    "SUMMARY_RESULT_LOSS", 
    "SUMMARY_RESULT_WIN", 
    "SUMMARY_STATUS", 
    "SUMMARY_WINRATE", 
    "TABLE_HEADER_PLAYER", 
    "TABLE_HEADER_POSITION", 
    "TABLE_SELECTPARTICIPATEBTN", 
    "TABLE_SELECTRATINGBTN", 
    "TABLE_SELECTREGISTRATIONBTN", 
    "TABLE_STRIPE_ALL_TITLE_ENUM", 
    "TABLE_STRIPE_BRONZE_TITLE", 
    "TABLE_STRIPE_GOLDCUSTOM_TITLE", 
    "TABLE_STRIPE_GOLD_TITLE", 
    "TABLE_STRIPE_IRON_TITLE", 
    "TABLE_STRIPE_SILVER_TITLE", 
    "TABLE_STRIPE_WOOD_TITLE", 
    "TASK_EVENTTYPE_ALL", 
    "TASK_EVENTTYPE_CLASS", 
    "TASK_EVENTTYPE_ENUM", 
    "TASK_EVENTTYPE_LEVEL", 
    "TASK_EVENTTYPE_NATION", 
    "TASK_EVENTTYPE_VEHICLE", 
    "TASK_OBJECTIVE_ALL_ENUM", 
    "TASK_OBJECTIVE_MAX_DAMAGEASSISTED", 
    "TASK_OBJECTIVE_MAX_DAMAGEDEALT", 
    "TASK_OBJECTIVE_MAX_ORIGINALXP", 
    "TASK_OBJECTIVE_MAX_XP", 
    "TASK_OBJECTIVE_SUM_DAMAGEASSISTED", 
    "TASK_OBJECTIVE_SUM_DAMAGEDEALT", 
    "TASK_OBJECTIVE_SUM_ORIGINALXP", 
    "TASK_OBJECTIVE_SUM_WINS", 
    "TASK_OBJECTIVE_SUM_XP", 
    "TASK_OBJPARAM_DAMAGEASSISTED", 
    "TASK_OBJPARAM_DAMAGEDEALT", 
    "TASK_OBJPARAM_ORIGINALXP", 
    "TASK_OBJPARAM_WINS", 
    "TASK_OBJPARAM_XP", 
    "TASK_SELECTION_ENUM", 
    "TASK_SELECTION_MAX", 
    "TASK_SELECTION_SUMALL", 
    "TASK_SELECTION_SUMMSEQN", 
    "TASK_SELECTION_SUMN", 
    "TASK_SELECTION_SUMSEQN", 
    "TIME_DAY_ENUM", 
    "TIME_DAY_TODAY", 
    "TIME_DAY_TOMORROW", 
    "TIME_DAY_YESTERDAY", 
    "TIME_EVENTFINISHED", 
    "TIME_PERIOD_DAY", 
    "TIME_PERIOD_ENUM", 
    "TIME_PERIOD_HOUR", 
    "TIME_PERIOD_MINUTE", 
    "TIME_TIMETO_END", 
    "TIME_TIMETO_ENDREGISTRATION", 
    "TIME_TIMETO_START", 
    "TOOLTIP_AWARDICON", 
    "TOOLTIP_TOP_AMOUNT_ENUM", 
    "TOOLTIP_TOP_AMOUNT_ORIGINALXP", 
    "TOOLTIP_TOP_AMOUNT_XP", 
    "TOOLTIP_TOP_DESCRIPTION_ALL_ENUM", 
    "TOOLTIP_TOP_DESCRIPTION_MAX_DAMAGEASSISTED", 
    "TOOLTIP_TOP_DESCRIPTION_MAX_DAMAGEDEALT", 
    "TOOLTIP_TOP_DESCRIPTION_MAX_ORIGINALXP", 
    "TOOLTIP_TOP_DESCRIPTION_MAX_XP", 
    "TOOLTIP_TOP_DESCRIPTION_SUM_DAMAGEASSISTED", 
    "TOOLTIP_TOP_DESCRIPTION_SUM_DAMAGEDEALT", 
    "TOOLTIP_TOP_DESCRIPTION_SUM_ORIGINALXP", 
    "TOOLTIP_TOP_DESCRIPTION_SUM_WINS", 
    "TOOLTIP_TOP_DESCRIPTION_SUM_XP", 
    "TOOLTIP_TOP_NOREWARDGROUP", 
    "TOOLTIP_TOP_REWARDGROUP", 
    "TOP_AVERAGEXP", 
    "TOP_PARTICIPATION_NOTFULL", 
    "TOP_PARTICIPATION_NOTINTOP", 
    "TOP_PARTICIPATION_NOTPARTICIPATED", 
    "TOP_POSITION", 
    "TOP_REASON_NOTFULL", 
    "VEHICLES_LEVEL", 
    "VEHICLES_TOOLTIP_CLASS", 
    "VEHICLES_TOOLTIP_LEVEL", 
    "VEHICLES_TOOLTIP_NATION", 
    "VEHICLES_VEHICLE", 
    "VEHICLES_VEHICLE_TOOLTIP", 
    "summary_description_max", 
    "summary_description_sum", 
    "summary_description_sumn", 
    "summary_description_sumseqn", 
    "summary_param_all", 
    "summary_result", 
    "table_stripe_all_title", 
    "task_eventtype", 
    "task_objective_all", 
    "task_selection", 
    "time_day", 
    "time_period", 
    "tooltip_top_amount", 
    "tooltip_top_description_all"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.summary_description_max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.summary_description_sum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.summary_description_sumn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.summary_description_sumseqn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.summary_param_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.summary_result

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.table_stripe_all_title

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.task_eventtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.task_objective_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.time_day

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.time_period

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.tooltip_top_amount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.tooltip_top_description_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_DATE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "END", 
    "PARTICIPANTS_FREEZE", 
    "PUBLISH", 
    "REWARDING", 
    "START"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_EventInfo__getConditionIcon", 
    "_EventInfo__getPrimeTimesTooltip", 
    "_EventInfo__getTaskIcon", 
    "_connectionMgr", 
    "_lobbyContext", 
    "getAwardInfo", 
    "getConditionInfo", 
    "getPopoverAlias", 
    "getServerData", 
    "getStatusData", 
    "getTaskInfo", 
    "getTopInfo", 
    "isRegistration"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo._EventInfo__getConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo._EventInfo__getPrimeTimesTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo._EventInfo__getTaskIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo.getAwardInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo.getConditionInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo.getPopoverAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo.getServerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo.getStatusData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo.getTaskInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo.getTopInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo.isRegistration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ONE_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Character and line based layer over a BufferedIOBase object, buffer.

encoding gives the name of the encoding that the stream will be
decoded or encoded with. It defaults to locale.getpreferredencoding.

errors determines the strictness of encoding and decoding (see the
codecs.register) and defaults to "strict".

newline controls how line endings are handled. It can be None, '',
'\n', '\r', and '\r\n'.  It works as follows:

* On input, if newline is None, universal newlines mode is
  enabled. Lines in the input can end in '\n', '\r', or '\r\n', and
  these are translated into '\n' before being returned to the
  caller. If it is '', universal newline mode is enabled, but line
  endings are returned to the caller untranslated. If it has any of
  the other legal values, input lines are only terminated by the given
  string, and the line ending is returned to the caller untranslated.

* On output, if newline is None, any '\n' characters written are
  translated to the system default line separator, os.linesep. If
  newline is '', no translation takes place. If newline is any of the
  other legal values, any '\n' characters written are translated to
  the given string.

If line_buffering is True, a call to flush is implied when a call to
write contains a newline character.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_CHUNK_SIZE", 
    "buffer", 
    "close", 
    "closed", 
    "detach", 
    "encoding", 
    "errors", 
    "fileno", 
    "flush", 
    "isatty", 
    "line_buffering", 
    "name", 
    "newlines", 
    "next", 
    "read", 
    "readable", 
    "readline", 
    "seek", 
    "seekable", 
    "tell", 
    "truncate", 
    "writable", 
    "write"
  ], 
  "bases": [
    "_io._TextIOBase"
  ]
}

**Additional Topics:** Localization and Text

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.close

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.detach

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.fileno

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.flush

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.isatty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.read

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.readable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.readline

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.seek

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.seekable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.tell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.truncate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.writable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.write

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.VEHICLE_CLASS_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.WOODEN_RIBBON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Condition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getInfo", 
    "getTooltip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Condition.getInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Condition"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Condition.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Condition"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._EventTypeTask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getInfo", 
    "getTooltip"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Task"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._EventTypeTask.getInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._EventTypeTask"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._EventTypeTask.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._EventTypeTask"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._PrimeTimeCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_connectionMgr", 
    "_lobbyContext", 
    "getInfo", 
    "getTooltip"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Condition"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._PrimeTimeCondition.getInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._PrimeTimeCondition"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._PrimeTimeCondition.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._PrimeTimeCondition"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._SelectionTask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getInfo", 
    "getTooltip", 
    "selectionWithCardinality"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Task"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._SelectionTask.getInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._SelectionTask"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._SelectionTask.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._SelectionTask"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_TopLeaderboard__getAmountTooltip", 
    "_TopLeaderboard__getDecoration", 
    "_TopLeaderboard__getDescriptionTooltip", 
    "_TopLeaderboard__getMyPosititon", 
    "_TopLeaderboard__getPicture", 
    "_TopLeaderboard__getRaitingType", 
    "_TopLeaderboard__getRibbon", 
    "_TopLeaderboard__getRibbonTooltip", 
    "_TopLeaderboard__getStatusValue", 
    "_TopLeaderboard__getTitle", 
    "getInfo", 
    "getValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard._TopLeaderboard__getAmountTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard._TopLeaderboard__getDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard._TopLeaderboard__getDescriptionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard._TopLeaderboard__getRaitingType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard._TopLeaderboard__getRibbonTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard._TopLeaderboard__getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._VehiclesCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getInfo", 
    "getTooltip", 
    "itemsCache"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Condition"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._VehiclesCondition.getInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._VehiclesCondition"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._VehiclesCondition.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._VehiclesCondition"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._es

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CANCELED", 
    "JOINED", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._readEventBoardsRewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.convertRewardsDictToBonusObjects

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.formatAttentionTextWithIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.formatErrorTextWithIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.formatTimeAndDate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ts)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.formatUpdateTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recalculationTS)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.getLevelBackgroundIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.getNationBigFlagIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nation, forVehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.makeCantJoinReasonTextVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event, playerData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.makeParameterTooltipVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method, amount, parameter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.makePrimeTimesTooltipVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (primeTimes, currentPeripheryID, getNameFunc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.readBonusSection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode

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

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.decode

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
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.encode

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
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.endswith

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
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.find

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
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.istitle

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
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.rfind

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
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.rsplit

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
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.split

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
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.startswith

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
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.strip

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
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.translate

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
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

**Additional Topics:** Localization and Text

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._SelectionTask - **INHERITS** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Task (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._SelectionTask - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._SelectionTask.getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._SelectionTask - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._SelectionTask.getTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper - **INHERITS** -> _io._TextIOBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.isatty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.truncate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.read (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.writable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.flush (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.seekable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.readline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.detach (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.seek (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.fileno (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.readable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.write (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.TextIOWrapper.tell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers - **IMPORTS** -> gui.event_boards.event_boards_timer (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Condition - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Condition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Condition.getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Condition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Condition.getTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._es - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.upper (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.isnumeric (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.startswith (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.lstrip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.rpartition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.isdigit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.endswith (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.splitlines (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.expandtabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.strip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.ljust (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.isdecimal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.rjust (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.isalnum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.rindex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.capitalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.format (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.find (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.decode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.isalpha (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.split (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.rstrip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode._formatter_parser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.translate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.istitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.index (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.swapcase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.islower (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.zfill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.rsplit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.encode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.count (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.lower (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.join (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.center (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.partition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.rfind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.isspace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode._formatter_field_name_split (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.title (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.unicode.isupper (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.CustomXMLGenerator - **INHERITS** -> xml.sax.saxutils.XMLGenerator (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.CustomXMLGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.CustomXMLGenerator.startDocument (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._EventTypeTask - **INHERITS** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Task (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._EventTypeTask - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._EventTypeTask.getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._EventTypeTask - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._EventTypeTask.getTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo.getServerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo._EventInfo__getConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo.getConditionInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo._EventInfo__getTaskIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo.getPopoverAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo.isRegistration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo.getTaskInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo.getTopInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo.getStatusData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo.getAwardInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventInfo._EventInfo__getPrimeTimesTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.VEHICLE_CLASS_NAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asMatrix (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asBlob (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeVector2s (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.copyToZip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeWideStrings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readVector3 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeInt64 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.childName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.getFirstIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.has_key (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readWideString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asString (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.write (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asVector4 (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asFloat (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readVector4s (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readFloat (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readInt64 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.cleanName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeBool (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readInt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readWideStrings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeVector3 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asVector2 (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readBlob (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeFloats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeVector4 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readBool (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readFloats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.createSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readStrings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asVector3 (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.parentSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asWideString (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeVector3s (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.keys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readVector4 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readVector2 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.isAttribute (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeStrings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readInts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.insertSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.createSectionFromString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asBinary (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.child (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.save (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asBool (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asInt64 (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.deleteSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.isNameClean (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeWideString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.rootSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeBlob (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeVector2 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writewriteVector4sBlob (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.values (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeFloat (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeInt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.references (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readVector3s (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.writeInts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.asInt (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.DataSection.readVector2s (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.table_stripe_all_title (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.summary_description_sumseqn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.summary_param_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.tooltip_top_description_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.summary_result (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.tooltip_top_amount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.task_objective_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.summary_description_sumn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.task_eventtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.time_day (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.summary_description_max (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.time_period (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_BOARDS.summary_description_sum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENT_DATE_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.BufferedIOBase - **INHERITS** -> _io._BufferedIOBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.BufferedIOBase - **INHERITS** -> io.IOBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._VehiclesCondition - **INHERITS** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Condition (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._VehiclesCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._VehiclesCondition.getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._VehiclesCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._VehiclesCondition.getTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._PrimeTimeCondition - **INHERITS** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Condition (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._PrimeTimeCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._PrimeTimeCondition.getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._PrimeTimeCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._PrimeTimeCondition.getTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EVENTBOARDS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard._TopLeaderboard__getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard._TopLeaderboard__getRaitingType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard._TopLeaderboard__getRibbonTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard._TopLeaderboard__getDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard._TopLeaderboard__getAmountTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard._TopLeaderboard__getDescriptionTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard.getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard.getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard._TopLeaderboard__getMyPosititon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard._TopLeaderboard__getStatusValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard._TopLeaderboard__getPicture (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._TopLeaderboard._TopLeaderboard__getRibbon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._BattleTypeCondition - **INHERITS** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Condition (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._BattleTypeCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._BattleTypeCondition.getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._BattleTypeCondition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._BattleTypeCondition.getTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Task - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Task - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Task.getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Task - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Task.getTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._et - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._op - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventHeader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventHeader.getTimerInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventHeader.getParticipateInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.EventHeader.getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._psr - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers - **IMPORTS** -> xmltodict (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._ObjectiveTask - **INHERITS** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._Task (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._ObjectiveTask - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._ObjectiveTask.getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._ObjectiveTask - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._ObjectiveTask.getTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers._cm - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_helpers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)