# gui.Scaleform.managers.windows_stored_data

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.managers.windows_stored_data
- **Objects:** 74
- **Updated:** 2026-12-02 11:03:47

## Objects

### gui.Scaleform.managers.windows_stored_data

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/managers/windows_stored_data.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "CarouselWindowStoredData", 
    "ChannelWindowStoredData", 
    "DATA_TYPE", 
    "DEF_TARGET_MASK", 
    "STORED_DATA_MAX_LENGTH", 
    "STORED_DATA_REV", 
    "SoftException", 
    "TARGET_ID", 
    "UniqueWindowStoredData", 
    "WindowGeometry", 
    "WindowStoredData", 
    "WindowViewMeta", 
    "WindowsStoredDataLoader", 
    "_WindowsStoredDataManager", 
    "_logger", 
    "_populateStoredData", 
    "_updateStoredData", 
    "absolute_import", 
    "basestring", 
    "defaultdict", 
    "functools", 
    "g_windowsStoredData", 
    "isClientIDValid", 
    "logging", 
    "namedtuple", 
    "round_py2_style_int", 
    "stored_window", 
    "viewitems"
  ]
}

### gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_clientID", 
    "getDataType", 
    "getFindCriteria", 
    "isRequiredWindow", 
    "make", 
    "pack"
  ], 
  "bases": [
    "gui.Scaleform.managers.windows_stored_data.WindowStoredData"
  ]
}

### gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData.getDataType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData.getFindCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData.isRequiredWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData.make

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_channelID", 
    "_protoType", 
    "getDataType", 
    "getFindCriteria", 
    "isRequiredWindow", 
    "make", 
    "pack"
  ], 
  "bases": [
    "gui.Scaleform.managers.windows_stored_data.WindowStoredData"
  ]
}

### gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData.getDataType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData.getFindCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData.isRequiredWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData.make

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.DATA_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CAROUSEL_WINDOW", 
    "CHANNEL_WINDOW", 
    "RANGE", 
    "UNIQUE_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.managers.windows_stored_data.DEF_TARGET_MASK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.managers.windows_stored_data.STORED_DATA_MAX_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

64

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.managers.windows_stored_data.STORED_DATA_REV

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.managers.windows_stored_data.SoftException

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

### gui.Scaleform.managers.windows_stored_data.TARGET_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CHANNEL_CAROUSEL", 
    "CHAT_MANAGEMENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_uniqueName", 
    "getDataType", 
    "getFindCriteria", 
    "isRequiredWindow", 
    "make", 
    "pack"
  ], 
  "bases": [
    "gui.Scaleform.managers.windows_stored_data.WindowStoredData"
  ]
}

### gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData.getDataType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData.getFindCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData.isRequiredWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData.make

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.WindowGeometry

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

WindowGeometry(x, y, width, height)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "height", 
    "width", 
    "x", 
    "y"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.managers.windows_stored_data.WindowGeometry._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowGeometry"
}

### gui.Scaleform.managers.windows_stored_data.WindowGeometry._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new WindowGeometry object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowGeometry"
}

### gui.Scaleform.managers.windows_stored_data.WindowGeometry._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new WindowGeometry object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowGeometry"
}

### gui.Scaleform.managers.windows_stored_data.WindowGeometry.height

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowGeometry"
}

### gui.Scaleform.managers.windows_stored_data.WindowGeometry.width

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowGeometry"
}

### gui.Scaleform.managers.windows_stored_data.WindowGeometry.x

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowGeometry"
}

### gui.Scaleform.managers.windows_stored_data.WindowGeometry.y

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowGeometry"
}

### gui.Scaleform.managers.windows_stored_data.WindowStoredData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_geometry", 
    "_trusted", 
    "getDataType", 
    "getFindCriteria", 
    "getGeometry", 
    "isRequiredWindow", 
    "isTrusted", 
    "make", 
    "pack", 
    "setGeometry", 
    "setTrusted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.managers.windows_stored_data.WindowStoredData.getDataType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.WindowStoredData.getFindCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.WindowStoredData.getGeometry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.WindowStoredData.isRequiredWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.WindowStoredData.isTrusted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.WindowStoredData.make

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.WindowStoredData.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.WindowStoredData.setGeometry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.WindowStoredData.setTrusted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowStoredData"
}

### gui.Scaleform.managers.windows_stored_data.WindowViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_getGeometryS", 
    "as_setGeometryS", 
    "onSourceLoaded", 
    "onTryClosing", 
    "onWindowMinimize"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta"
  ]
}

### gui.Scaleform.managers.windows_stored_data.WindowViewMeta.as_getGeometryS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowViewMeta"
}

### gui.Scaleform.managers.windows_stored_data.WindowViewMeta.as_setGeometryS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowViewMeta"
}

### gui.Scaleform.managers.windows_stored_data.WindowViewMeta.onSourceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowViewMeta"
}

### gui.Scaleform.managers.windows_stored_data.WindowViewMeta.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowViewMeta"
}

### gui.Scaleform.managers.windows_stored_data.WindowViewMeta.onWindowMinimize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowViewMeta"
}

### gui.Scaleform.managers.windows_stored_data.WindowsStoredDataLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "flush", 
    "load"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.managers.windows_stored_data.WindowsStoredDataLoader.flush

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mask, records)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowsStoredDataLoader"
}

### gui.Scaleform.managers.windows_stored_data.WindowsStoredDataLoader.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.WindowsStoredDataLoader"
}

### gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "addData", 
    "addTarget", 
    "getData", 
    "getMap", 
    "isTargetEnabled", 
    "removeTarget", 
    "setTrustedCriteria", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.addData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, dataType, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager"
}

### gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.addTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager"
}

### gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager"
}

### gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.getMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, dataType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager"
}

### gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.isTargetEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager"
}

### gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.removeTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager"
}

### gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.setTrustedCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager"
}

### gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager"
}

### gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager"
}

### gui.Scaleform.managers.windows_stored_data._logger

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

### gui.Scaleform.managers.windows_stored_data._populateStoredData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetID, window)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.managers.windows_stored_data._updateStoredData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetID, dataType, pyWindow)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.managers.windows_stored_data.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.managers.windows_stored_data.defaultdict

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

### gui.Scaleform.managers.windows_stored_data.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.windows_stored_data.defaultdict"
}

### gui.Scaleform.managers.windows_stored_data.g_windowsStoredData

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_WindowsStoredDataManager__targetMask", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_WindowsStoredDataManager__isStarted", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_WindowsStoredDataManager__storedData", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_WindowsStoredDataManager__supported", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_WindowsStoredDataManager__trustedCriteria", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_WindowsStoredDataManager__loader", 
      "type": "gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader"
    }
  ], 
  "class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager"
}

### gui.Scaleform.managers.windows_stored_data.isClientIDValid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clientID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.managers.windows_stored_data.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.managers.windows_stored_data.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.managers.windows_stored_data.stored_window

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

### gui.Scaleform.managers.windows_stored_data.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.managers.windows_stored_data.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.defaultdict - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.defaultdict.copy (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.DATA_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.WindowsStoredDataLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.WindowsStoredDataLoader - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.WindowsStoredDataLoader.load (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowsStoredDataLoader - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.WindowsStoredDataLoader.flush (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data - **IMPORTS** -> functools (Runtime module namespace reference)
- gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData - **INHERITS** -> gui.Scaleform.managers.windows_stored_data.WindowStoredData (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData.make (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData.isRequiredWindow (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData.getFindCriteria (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData.pack (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.ChannelWindowStoredData.getDataType (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.TARGET_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.getData (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.isTargetEnabled (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.removeTarget (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.stop (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.addData (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.getMap (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.start (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.setTrustedCriteria (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager.addTarget (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowGeometry - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.WindowGeometry - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.WindowGeometry._make (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowGeometry - **DECLARES_PROPERTY** -> gui.Scaleform.managers.windows_stored_data.WindowGeometry.height (Runtime property descriptor)
- gui.Scaleform.managers.windows_stored_data.WindowGeometry - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.WindowGeometry._replace (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowGeometry - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.WindowGeometry._asdict (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowGeometry - **DECLARES_PROPERTY** -> gui.Scaleform.managers.windows_stored_data.WindowGeometry.width (Runtime property descriptor)
- gui.Scaleform.managers.windows_stored_data.WindowGeometry - **DECLARES_PROPERTY** -> gui.Scaleform.managers.windows_stored_data.WindowGeometry.y (Runtime property descriptor)
- gui.Scaleform.managers.windows_stored_data.WindowGeometry - **DECLARES_PROPERTY** -> gui.Scaleform.managers.windows_stored_data.WindowGeometry.x (Runtime property descriptor)
- gui.Scaleform.managers.windows_stored_data.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.stored_window - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.WindowStoredData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.WindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.WindowStoredData.setGeometry (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.WindowStoredData.make (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.WindowStoredData.isRequiredWindow (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.WindowStoredData.getGeometry (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.WindowStoredData.setTrusted (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.WindowStoredData.isTrusted (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.WindowStoredData.getFindCriteria (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.WindowStoredData.pack (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.WindowStoredData.getDataType (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.managers.windows_stored_data.WindowViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.WindowViewMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.WindowViewMeta.as_getGeometryS (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowViewMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.WindowViewMeta.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowViewMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.WindowViewMeta.onSourceLoaded (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowViewMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.WindowViewMeta.onTryClosing (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.WindowViewMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.WindowViewMeta.as_setGeometryS (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData - **INHERITS** -> gui.Scaleform.managers.windows_stored_data.WindowStoredData (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData.make (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData.isRequiredWindow (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData.getFindCriteria (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData.pack (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.UniqueWindowStoredData.getDataType (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.managers.windows_stored_data - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager (Instance found in module global namespace)
- gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData - **INHERITS** -> gui.Scaleform.managers.windows_stored_data.WindowStoredData (Runtime class __bases__)
- gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData.make (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData.isRequiredWindow (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData.getFindCriteria (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData.pack (Runtime class dictionary)
- gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData - **DECLARES_METHOD** -> gui.Scaleform.managers.windows_stored_data.CarouselWindowStoredData.getDataType (Runtime class dictionary)