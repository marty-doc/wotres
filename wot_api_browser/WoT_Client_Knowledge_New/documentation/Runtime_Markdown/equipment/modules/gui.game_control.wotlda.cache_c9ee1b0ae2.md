# gui.game_control.wotlda.cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.wotlda.cache
- **Objects:** 33
- **Updated:** 2026-12-02 11:05:38

## Objects

### gui.game_control.wotlda.cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/wotlda/cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "Any", 
    "CrewCache", 
    "Dict", 
    "EasyTankEquipCache", 
    "EquipmentForSubscribersCache", 
    "FileLocalCache", 
    "LAST_UPDATE_TIMESTAMP", 
    "SupportedWTRRange", 
    "WotldaCache", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "os"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.CrewCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_CACHE_TYPE", 
    "getLoadout"
  ], 
  "bases": [
    "gui.game_control.wotlda.cache.WotldaCache"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.wotlda.cache.CrewCache.getLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.CrewCache"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.wotlda.cache.Dict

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

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.Dict"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.EasyTankEquipCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_CACHE_TYPE", 
    "getLoadout"
  ], 
  "bases": [
    "gui.game_control.wotlda.cache.WotldaCache"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wotlda.cache.EasyTankEquipCache.getLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.EasyTankEquipCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wotlda.cache.EquipmentForSubscribersCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_CACHE_TYPE", 
    "getLoadout"
  ], 
  "bases": [
    "gui.game_control.wotlda.cache.WotldaCache"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.wotlda.cache.EquipmentForSubscribersCache.getLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.EquipmentForSubscribersCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.wotlda.cache.FileLocalCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_FileLocalCache__internal", 
    "_buildLocalCachePath", 
    "_getCache", 
    "_io", 
    "_ioEnabled", 
    "_onRead", 
    "_setCache", 
    "clear", 
    "onRead", 
    "read", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.FileLocalCache._buildLocalCachePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.FileLocalCache"
}

**Additional Topics:** File System and Packages, User Interface

### gui.game_control.wotlda.cache.FileLocalCache._getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.FileLocalCache"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.FileLocalCache._onRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.FileLocalCache"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.FileLocalCache._setCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.FileLocalCache"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.FileLocalCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.FileLocalCache"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.FileLocalCache.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.FileLocalCache"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.FileLocalCache.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.FileLocalCache"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.LAST_UPDATE_TIMESTAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

updated_at

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.SupportedWTRRange

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "GOLD", 
    "LEGEND", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "allRanges"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.SupportedWTRRange._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.SupportedWTRRange"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.SupportedWTRRange.allRanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.SupportedWTRRange"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.WotldaCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_CACHE_TYPE", 
    "_getCache", 
    "_setCache", 
    "clear", 
    "clearCache", 
    "deleteCacheFile", 
    "getLoadout", 
    "getUpdatedAtTimestamp", 
    "isCacheEmpty", 
    "update"
  ], 
  "bases": [
    "helpers.local_cache.FileLocalCache"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.WotldaCache._getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.WotldaCache"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.WotldaCache._setCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.WotldaCache"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.WotldaCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.WotldaCache"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.WotldaCache.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.WotldaCache"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.WotldaCache.deleteCacheFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.WotldaCache"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.WotldaCache.getLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.WotldaCache"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.WotldaCache.getUpdatedAtTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.WotldaCache"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.WotldaCache.isCacheEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.WotldaCache"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache.WotldaCache.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.cache.WotldaCache"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.cache._logger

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

## Relationships

- gui.game_control.wotlda.cache.EquipmentForSubscribersCache - **INHERITS** -> gui.game_control.wotlda.cache.WotldaCache (Runtime class __bases__)
- gui.game_control.wotlda.cache.EquipmentForSubscribersCache - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.EquipmentForSubscribersCache.getLoadout (Runtime class dictionary)
- gui.game_control.wotlda.cache.FileLocalCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wotlda.cache.FileLocalCache - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.FileLocalCache._onRead (Runtime class dictionary)
- gui.game_control.wotlda.cache.FileLocalCache - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.FileLocalCache.read (Runtime class dictionary)
- gui.game_control.wotlda.cache.FileLocalCache - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.FileLocalCache.clear (Runtime class dictionary)
- gui.game_control.wotlda.cache.FileLocalCache - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.FileLocalCache.write (Runtime class dictionary)
- gui.game_control.wotlda.cache.FileLocalCache - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.FileLocalCache._buildLocalCachePath (Runtime class dictionary)
- gui.game_control.wotlda.cache.FileLocalCache - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.FileLocalCache._getCache (Runtime class dictionary)
- gui.game_control.wotlda.cache.FileLocalCache - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.FileLocalCache._setCache (Runtime class dictionary)
- gui.game_control.wotlda.cache - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.wotlda.cache.SupportedWTRRange - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.wotlda.cache.SupportedWTRRange - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.SupportedWTRRange._member_type_ (Runtime class dictionary)
- gui.game_control.wotlda.cache.SupportedWTRRange - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.SupportedWTRRange.allRanges (Runtime class dictionary)
- gui.game_control.wotlda.cache.WotldaCache - **INHERITS** -> helpers.local_cache.FileLocalCache (Runtime class __bases__)
- gui.game_control.wotlda.cache.WotldaCache - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.WotldaCache.isCacheEmpty (Runtime class dictionary)
- gui.game_control.wotlda.cache.WotldaCache - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.WotldaCache.clearCache (Runtime class dictionary)
- gui.game_control.wotlda.cache.WotldaCache - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.WotldaCache.clear (Runtime class dictionary)
- gui.game_control.wotlda.cache.WotldaCache - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.WotldaCache.update (Runtime class dictionary)
- gui.game_control.wotlda.cache.WotldaCache - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.WotldaCache.deleteCacheFile (Runtime class dictionary)
- gui.game_control.wotlda.cache.WotldaCache - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.WotldaCache.getLoadout (Runtime class dictionary)
- gui.game_control.wotlda.cache.WotldaCache - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.WotldaCache.getUpdatedAtTimestamp (Runtime class dictionary)
- gui.game_control.wotlda.cache.WotldaCache - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.WotldaCache._getCache (Runtime class dictionary)
- gui.game_control.wotlda.cache.WotldaCache - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.WotldaCache._setCache (Runtime class dictionary)
- gui.game_control.wotlda.cache - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.wotlda.cache.CrewCache - **INHERITS** -> gui.game_control.wotlda.cache.WotldaCache (Runtime class __bases__)
- gui.game_control.wotlda.cache.CrewCache - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.CrewCache.getLoadout (Runtime class dictionary)
- gui.game_control.wotlda.cache.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.game_control.wotlda.cache.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- gui.game_control.wotlda.cache.Dict - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.Dict._gorg (Runtime class dictionary)
- gui.game_control.wotlda.cache.EasyTankEquipCache - **INHERITS** -> gui.game_control.wotlda.cache.WotldaCache (Runtime class __bases__)
- gui.game_control.wotlda.cache.EasyTankEquipCache - **DECLARES_METHOD** -> gui.game_control.wotlda.cache.EasyTankEquipCache.getLoadout (Runtime class dictionary)
- gui.game_control.wotlda.cache - **IMPORTS** -> os (Runtime module namespace reference)