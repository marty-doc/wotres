# ArenaType

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/ArenaType
- **Objects:** 121
- **Updated:** 2026-12-02 10:56:36

## Objects

### ArenaType

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/ArenaType.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 114, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_IDS", 
    "ARENA_GAMEPLAY_IDS", 
    "ARENA_GAMEPLAY_NAMES", 
    "ARENA_TYPE_XML_PATH", 
    "ASPECT", 
    "AXIS_ALIGNED_DIRECTION", 
    "ArenaType", 
    "CAMOUFLAGE_KINDS", 
    "CHAT_COMMAND_FLAGS", 
    "Dict", 
    "DictObj", 
    "EpicSectorGrid", 
    "EpicSectorSettings", 
    "FrontLinesAlgorithmSettings", 
    "FrontLinesGeometrySettings", 
    "GeometryType", 
    "IS_BASEAPP", 
    "IS_BOT", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "IS_WEB", 
    "LOG_CURRENT_EXCEPTION", 
    "MinimapLayerType", 
    "OvertimeMechanicSettings", 
    "PICKLER_PROTOCOL_METHODS", 
    "ReconSettings", 
    "RecoveryMechanicSettings", 
    "ResMgr", 
    "SectorProtectionZoneSettings", 
    "SectorSettings", 
    "SoftException", 
    "SpaceVisibilityFlags", 
    "SpaceVisibilityFlagsFactory", 
    "TEAMS_IN_ARENA", 
    "Vector2", 
    "VisualScriptTag", 
    "WGPickleSerializer", 
    "_BonusTypeOverridesMixin", 
    "_CacheSerializer", 
    "_DEFAULT_XML", 
    "_DroneSettingHolder", 
    "_LIST_XML", 
    "_readBoundingBox", 
    "_readCache", 
    "_readFloat", 
    "_readFloatArray", 
    "_readInt", 
    "_readString", 
    "_readVisualScript", 
    "_readVisualScriptSection", 
    "_xml", 
    "absolute_import", 
    "buildArenaTypeID", 
    "defaultdict", 
    "division", 
    "g_cache", 
    "g_gameplayNames", 
    "g_gameplaysMask", 
    "g_geometryCache", 
    "g_geometryNamesToIDs", 
    "g_spaceCache", 
    "getCompositeVisibilityMask", 
    "getGameplayIDForName", 
    "getGameplayIDsForMask", 
    "getGameplayName", 
    "getGameplaysMask", 
    "getVisibilityMask", 
    "i18n", 
    "init", 
    "os", 
    "parseTypeID", 
    "partial", 
    "pdc", 
    "readVisualScriptSection", 
    "viewitems", 
    "viewvalues", 
    "xrange"
  ]
}

**Additional Topics:** Equipment and Consumables

### ArenaType.ARENA_TYPE_XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/arena_defs/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### ArenaType.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ArenaType.AXIS_ALIGNED_DIRECTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FROM_NAME", 
    "MINUS_X", 
    "MINUS_Z", 
    "OPPOSITE", 
    "PLUS_X", 
    "PLUS_Z", 
    "RANGE", 
    "TO_COORDINATES", 
    "_AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal", 
    "getBoundingBoxSegmentByDirection", 
    "getBoundingBoxSegmentByDirection3D", 
    "toVector"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### ArenaType.AXIS_ALIGNED_DIRECTION._AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bounds, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.AXIS_ALIGNED_DIRECTION"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.AXIS_ALIGNED_DIRECTION.getBoundingBoxSegmentByDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bounds, dir)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.AXIS_ALIGNED_DIRECTION"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.AXIS_ALIGNED_DIRECTION.getBoundingBoxSegmentByDirection3D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bounds, dir)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.AXIS_ALIGNED_DIRECTION"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.AXIS_ALIGNED_DIRECTION.toVector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.AXIS_ALIGNED_DIRECTION"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.ArenaType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "ArenaType._BonusTypeOverridesMixin"
  ]
}

**Additional Topics:** Equipment and Consumables

### ArenaType.CHAT_COMMAND_FLAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "EPIC_BATTLE_COMMANDS", 
    "FLAG_BY_NAME", 
    "NAMES"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ArenaType.Dict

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

**Additional Topics:** Equipment and Consumables

### ArenaType.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.Dict"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.DictObj

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Equipment and Consumables

### ArenaType.EpicSectorGrid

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

**Additional Topics:** Equipment and Consumables

### ArenaType.EpicSectorSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ArenaType.FrontLinesAlgorithmSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_readFloats", 
    "_readInts", 
    "_readXmlSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ArenaType.FrontLinesAlgorithmSettings._readFloats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, *names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.FrontLinesAlgorithmSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ArenaType.FrontLinesAlgorithmSettings._readInts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, *names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.FrontLinesAlgorithmSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ArenaType.FrontLinesAlgorithmSettings._readXmlSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.FrontLinesAlgorithmSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ArenaType.FrontLinesGeometrySettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readXmlFronts"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ArenaType.FrontLinesGeometrySettings._readXmlFronts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.FrontLinesGeometrySettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ArenaType.GeometryType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "ArenaType._BonusTypeOverridesMixin"
  ]
}

**Additional Topics:** Equipment and Consumables

### ArenaType.IS_BASEAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables

### ArenaType.IS_BOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.IS_CELLAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables

### ArenaType.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ArenaType.IS_WEB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### ArenaType.MinimapLayerType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALERT", 
    "ALL", 
    "BASE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### ArenaType.OvertimeMechanicSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_readInts", 
    "_readXmlSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ArenaType.OvertimeMechanicSettings._readInts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, *names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.OvertimeMechanicSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ArenaType.OvertimeMechanicSettings._readXmlSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.OvertimeMechanicSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ArenaType.ReconSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readXmlReconFlyDirections"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ArenaType.ReconSettings._readXmlReconFlyDirections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.ReconSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ArenaType.RecoveryMechanicSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_readInts", 
    "_readXmlSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ArenaType.RecoveryMechanicSettings._readInts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, *names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.RecoveryMechanicSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ArenaType.RecoveryMechanicSettings._readXmlSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.RecoveryMechanicSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ArenaType.ResMgr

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### ArenaType.ResMgr.addToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ftPath, xml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.ResMgr"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### ArenaType.ResMgr.findFirstPathOccurrence

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.ResMgr"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### ArenaType.ResMgr.isInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.ResMgr"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### ArenaType.ResMgr.openSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.ResMgr"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, XML and Game Configuration

### ArenaType.ResMgr.purge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.ResMgr"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### ArenaType.SectorProtectionZoneSettings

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

**Additional Topics:** Armor and Protection, Equipment and Consumables, Maps and Environment, Resources and Configuration

### ArenaType.SectorSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ArenaType.SoftException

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### ArenaType.SpaceVisibilityFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "FLAGS_CONFIG_SECTION", 
    "_CONFIG_DIRECTORY", 
    "_CONFIG_FILE", 
    "_ERROR_BIT_INDEX", 
    "_HANGAR_CONFIG_SECTION", 
    "_SERVER_FLAGS_NUMBER", 
    "_SpaceVisibilityFlags__formMapping", 
    "_SpaceVisibilityFlags__formSettingPath", 
    "_SpaceVisibilityFlags__isHangarSpace", 
    "getMaskForGameplayID", 
    "getMaskForGameplayIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### ArenaType.SpaceVisibilityFlags._SpaceVisibilityFlags__formMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flagsSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.SpaceVisibilityFlags"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### ArenaType.SpaceVisibilityFlags._SpaceVisibilityFlags__formSettingPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.SpaceVisibilityFlags"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, File System and Packages

### ArenaType.SpaceVisibilityFlags._SpaceVisibilityFlags__isHangarSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (settingsSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.SpaceVisibilityFlags"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage

### ArenaType.SpaceVisibilityFlags.getMaskForGameplayID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameplayID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.SpaceVisibilityFlags"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### ArenaType.SpaceVisibilityFlags.getMaskForGameplayIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameplayIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.SpaceVisibilityFlags"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### ArenaType.SpaceVisibilityFlagsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_g_cache", 
    "create"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### ArenaType.SpaceVisibilityFlagsFactory.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.SpaceVisibilityFlagsFactory"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### ArenaType.TEAMS_IN_ARENA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ANY_TEAM", 
    "MAX_TEAMS", 
    "MIN_TEAMS"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### ArenaType.Vector2

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ArenaType.Vector2.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.Vector2.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### ArenaType.Vector2.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### ArenaType.Vector2.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### ArenaType.Vector2.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### ArenaType.Vector2.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.Vector2.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.Vector2.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.Vector2.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.Vector2.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.Vector2.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.Vector2.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.Vector2.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.Vector2.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.Vector2.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.Vector2.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.Vector2.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector2, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.Vector2.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.Vector2.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.Vector2.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.Vector2.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ArenaType.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.VisualScriptTag

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

visualScript

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.WGPickleSerializer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "deserialize", 
    "rollbackSideEffects", 
    "serialize"
  ], 
  "bases": [
    "persistent_data_cache_common.serializers.ISerializer"
  ]
}

**Additional Topics:** Equipment and Consumables

### ArenaType.WGPickleSerializer.deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serializedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.WGPickleSerializer"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.WGPickleSerializer.rollbackSideEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.WGPickleSerializer"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### ArenaType.WGPickleSerializer.serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.WGPickleSerializer"
}

**Additional Topics:** Equipment and Consumables

### ArenaType._BonusTypeOverridesMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "setBonusTypeCfg", 
    "useBonusTypeOverrides"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ArenaType._BonusTypeOverridesMixin.setBonusTypeCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cfg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType._BonusTypeOverridesMixin"
}

**Additional Topics:** Equipment and Consumables

### ArenaType._BonusTypeOverridesMixin.useBonusTypeOverrides

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType._BonusTypeOverridesMixin"
}

**Additional Topics:** Equipment and Consumables

### ArenaType._CacheSerializer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "deserialize", 
    "rollbackSideEffects"
  ], 
  "bases": [
    "persistent_data_cache_common.serializers.WGPickleSerializer"
  ]
}

**Additional Topics:** Equipment and Consumables

### ArenaType._CacheSerializer.deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serializedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType._CacheSerializer"
}

**Additional Topics:** Equipment and Consumables

### ArenaType._CacheSerializer.rollbackSideEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType._CacheSerializer"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### ArenaType._DEFAULT_XML

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/arena_defs/_default_.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### ArenaType._DroneSettingHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "getDefault", 
    "getSpecificItemsCount", 
    "getValue", 
    "setDefault", 
    "setValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ArenaType._DroneSettingHolder.getDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType._DroneSettingHolder"
}

**Additional Topics:** Equipment and Consumables

### ArenaType._DroneSettingHolder.getSpecificItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType._DroneSettingHolder"
}

**Additional Topics:** Equipment and Consumables

### ArenaType._DroneSettingHolder.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeLabel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType._DroneSettingHolder"
}

**Additional Topics:** Equipment and Consumables

### ArenaType._DroneSettingHolder.setDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType._DroneSettingHolder"
}

**Additional Topics:** Equipment and Consumables

### ArenaType._DroneSettingHolder.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeLabel, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType._DroneSettingHolder"
}

**Additional Topics:** Equipment and Consumables

### ArenaType._LIST_XML

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/arena_defs/_list_.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### ArenaType._readBoundingBox

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ArenaType._readCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isFullCache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ArenaType._readFloat

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ArenaType._readFloatArray

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ArenaType._readInt

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ArenaType._readString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ArenaType._readVisualScript

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ArenaType._readVisualScriptSection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ArenaType.buildArenaTypeID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameplayID, geometryID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ArenaType.defaultdict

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ArenaType.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaType.defaultdict"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.g_gameplaysMask

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1146951

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### ArenaType.getCompositeVisibilityMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (geometryID, gameplayIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### ArenaType.getGameplayIDForName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameplayName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ArenaType.getGameplayIDsForMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameplaysMask)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ArenaType.getGameplayName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameplayID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ArenaType.getGameplaysMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameplayNames)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ArenaType.getVisibilityMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### ArenaType.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isFullCache=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ArenaType.parseTypeID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ArenaType.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ArenaType.readVisualScriptSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### ArenaType.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### ArenaType.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### ArenaType.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

## Relationships

- ArenaType.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaType - **IMPORTS** -> os (Runtime module namespace reference)
- ArenaType._DroneSettingHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaType._DroneSettingHolder - **DECLARES_METHOD** -> ArenaType._DroneSettingHolder.setValue (Runtime class dictionary)
- ArenaType._DroneSettingHolder - **DECLARES_METHOD** -> ArenaType._DroneSettingHolder.setDefault (Runtime class dictionary)
- ArenaType._DroneSettingHolder - **DECLARES_METHOD** -> ArenaType._DroneSettingHolder.getSpecificItemsCount (Runtime class dictionary)
- ArenaType._DroneSettingHolder - **DECLARES_METHOD** -> ArenaType._DroneSettingHolder.getValue (Runtime class dictionary)
- ArenaType._DroneSettingHolder - **DECLARES_METHOD** -> ArenaType._DroneSettingHolder.getDefault (Runtime class dictionary)
- ArenaType.SectorSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaType.RecoveryMechanicSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaType.RecoveryMechanicSettings - **DECLARES_METHOD** -> ArenaType.RecoveryMechanicSettings._readXmlSettings (Runtime class dictionary)
- ArenaType.RecoveryMechanicSettings - **DECLARES_METHOD** -> ArenaType.RecoveryMechanicSettings._readInts (Runtime class dictionary)
- ArenaType.DictObj - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- ArenaType.MinimapLayerType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaType.WGPickleSerializer - **INHERITS** -> persistent_data_cache_common.serializers.ISerializer (Runtime class __bases__)
- ArenaType.WGPickleSerializer - **DECLARES_METHOD** -> ArenaType.WGPickleSerializer.deserialize (Runtime class dictionary)
- ArenaType.WGPickleSerializer - **DECLARES_METHOD** -> ArenaType.WGPickleSerializer.rollbackSideEffects (Runtime class dictionary)
- ArenaType.WGPickleSerializer - **DECLARES_METHOD** -> ArenaType.WGPickleSerializer.serialize (Runtime class dictionary)
- ArenaType._BonusTypeOverridesMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaType._BonusTypeOverridesMixin - **DECLARES_METHOD** -> ArenaType._BonusTypeOverridesMixin.useBonusTypeOverrides (Runtime class dictionary)
- ArenaType._BonusTypeOverridesMixin - **DECLARES_METHOD** -> ArenaType._BonusTypeOverridesMixin.setBonusTypeCfg (Runtime class dictionary)
- ArenaType.EpicSectorSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaType - **IMPORTS** -> persistent_data_cache_common (Runtime module namespace reference)
- ArenaType.EpicSectorGrid - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaType - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- ArenaType.SectorProtectionZoneSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaType.ResMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaType.ResMgr - **DECLARES_METHOD** -> ArenaType.ResMgr.isInCache (Runtime class dictionary)
- ArenaType.ResMgr - **DECLARES_METHOD** -> ArenaType.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- ArenaType.ResMgr - **DECLARES_METHOD** -> ArenaType.ResMgr.openSection (Runtime class dictionary)
- ArenaType.ResMgr - **DECLARES_METHOD** -> ArenaType.ResMgr.purge (Runtime class dictionary)
- ArenaType.ResMgr - **DECLARES_METHOD** -> ArenaType.ResMgr.addToCache (Runtime class dictionary)
- ArenaType.ArenaType - **INHERITS** -> ArenaType._BonusTypeOverridesMixin (Runtime class __bases__)
- ArenaType.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaType.SpaceVisibilityFlagsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaType.SpaceVisibilityFlagsFactory - **DECLARES_METHOD** -> ArenaType.SpaceVisibilityFlagsFactory.create (Runtime class dictionary)
- ArenaType.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaType.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- ArenaType.Vector2 - **DECLARES_METHOD** -> ArenaType.Vector2.set (Runtime class dictionary)
- ArenaType.Vector2 - **DECLARES_METHOD** -> ArenaType.Vector2.flatDistTo (Runtime class dictionary)
- ArenaType.Vector2 - **DECLARES_PROPERTY** -> ArenaType.Vector2.y (Runtime property descriptor)
- ArenaType.Vector2 - **DECLARES_METHOD** -> ArenaType.Vector2.tuple (Runtime class dictionary)
- ArenaType.Vector2 - **DECLARES_PROPERTY** -> ArenaType.Vector2.length (Runtime property descriptor)
- ArenaType.Vector2 - **DECLARES_METHOD** -> ArenaType.Vector2.normalise (Runtime class dictionary)
- ArenaType.Vector2 - **DECLARES_PROPERTY** -> ArenaType.Vector2.lengthSquared (Runtime property descriptor)
- ArenaType.Vector2 - **DECLARES_METHOD** -> ArenaType.Vector2.distSqrTo (Runtime class dictionary)
- ArenaType.Vector2 - **DECLARES_METHOD** -> ArenaType.Vector2.distTo (Runtime class dictionary)
- ArenaType.Vector2 - **DECLARES_PROPERTY** -> ArenaType.Vector2.x (Runtime property descriptor)
- ArenaType.Vector2 - **DECLARES_METHOD** -> ArenaType.Vector2.angle (Runtime class dictionary)
- ArenaType.Vector2 - **DECLARES_PROPERTY** -> ArenaType.Vector2.isReference (Runtime property descriptor)
- ArenaType.Vector2 - **DECLARES_METHOD** -> ArenaType.Vector2.cross2D (Runtime class dictionary)
- ArenaType.Vector2 - **DECLARES_METHOD** -> ArenaType.Vector2.getVector (Runtime class dictionary)
- ArenaType.Vector2 - **DECLARES_METHOD** -> ArenaType.Vector2.scale (Runtime class dictionary)
- ArenaType.Vector2 - **DECLARES_METHOD** -> ArenaType.Vector2.setVector (Runtime class dictionary)
- ArenaType.Vector2 - **DECLARES_METHOD** -> ArenaType.Vector2.list (Runtime class dictionary)
- ArenaType.Vector2 - **DECLARES_METHOD** -> ArenaType.Vector2.setPitchYaw (Runtime class dictionary)
- ArenaType.Vector2 - **DECLARES_METHOD** -> ArenaType.Vector2.signedAngle (Runtime class dictionary)
- ArenaType.Vector2 - **DECLARES_METHOD** -> ArenaType.Vector2.flatDistSqrTo (Runtime class dictionary)
- ArenaType.Vector2 - **DECLARES_METHOD** -> ArenaType.Vector2.dot (Runtime class dictionary)
- ArenaType.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- ArenaType.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- ArenaType.Dict - **DECLARES_METHOD** -> ArenaType.Dict._gorg (Runtime class dictionary)
- ArenaType.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- ArenaType.AXIS_ALIGNED_DIRECTION - **DECLARES_METHOD** -> ArenaType.AXIS_ALIGNED_DIRECTION._AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal (Runtime class dictionary)
- ArenaType.AXIS_ALIGNED_DIRECTION - **DECLARES_METHOD** -> ArenaType.AXIS_ALIGNED_DIRECTION.getBoundingBoxSegmentByDirection3D (Runtime class dictionary)
- ArenaType.AXIS_ALIGNED_DIRECTION - **DECLARES_METHOD** -> ArenaType.AXIS_ALIGNED_DIRECTION.getBoundingBoxSegmentByDirection (Runtime class dictionary)
- ArenaType.AXIS_ALIGNED_DIRECTION - **DECLARES_METHOD** -> ArenaType.AXIS_ALIGNED_DIRECTION.toVector (Runtime class dictionary)
- ArenaType.SpaceVisibilityFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaType.SpaceVisibilityFlags - **DECLARES_METHOD** -> ArenaType.SpaceVisibilityFlags._SpaceVisibilityFlags__formSettingPath (Runtime class dictionary)
- ArenaType.SpaceVisibilityFlags - **DECLARES_METHOD** -> ArenaType.SpaceVisibilityFlags.getMaskForGameplayIDs (Runtime class dictionary)
- ArenaType.SpaceVisibilityFlags - **DECLARES_METHOD** -> ArenaType.SpaceVisibilityFlags._SpaceVisibilityFlags__isHangarSpace (Runtime class dictionary)
- ArenaType.SpaceVisibilityFlags - **DECLARES_METHOD** -> ArenaType.SpaceVisibilityFlags._SpaceVisibilityFlags__formMapping (Runtime class dictionary)
- ArenaType.SpaceVisibilityFlags - **DECLARES_METHOD** -> ArenaType.SpaceVisibilityFlags.getMaskForGameplayID (Runtime class dictionary)
- ArenaType - **IMPORTS** -> items._xml (Runtime module namespace reference)
- ArenaType.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- ArenaType.defaultdict - **DECLARES_METHOD** -> ArenaType.defaultdict.copy (Runtime class dictionary)
- ArenaType.OvertimeMechanicSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaType.OvertimeMechanicSettings - **DECLARES_METHOD** -> ArenaType.OvertimeMechanicSettings._readXmlSettings (Runtime class dictionary)
- ArenaType.OvertimeMechanicSettings - **DECLARES_METHOD** -> ArenaType.OvertimeMechanicSettings._readInts (Runtime class dictionary)
- ArenaType.FrontLinesAlgorithmSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaType.FrontLinesAlgorithmSettings - **DECLARES_METHOD** -> ArenaType.FrontLinesAlgorithmSettings._readFloats (Runtime class dictionary)
- ArenaType.FrontLinesAlgorithmSettings - **DECLARES_METHOD** -> ArenaType.FrontLinesAlgorithmSettings._readXmlSettings (Runtime class dictionary)
- ArenaType.FrontLinesAlgorithmSettings - **DECLARES_METHOD** -> ArenaType.FrontLinesAlgorithmSettings._readInts (Runtime class dictionary)
- ArenaType._CacheSerializer - **INHERITS** -> persistent_data_cache_common.serializers.WGPickleSerializer (Runtime class __bases__)
- ArenaType._CacheSerializer - **DECLARES_METHOD** -> ArenaType._CacheSerializer.deserialize (Runtime class dictionary)
- ArenaType._CacheSerializer - **DECLARES_METHOD** -> ArenaType._CacheSerializer.rollbackSideEffects (Runtime class dictionary)
- ArenaType.ReconSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaType.ReconSettings - **DECLARES_METHOD** -> ArenaType.ReconSettings._readXmlReconFlyDirections (Runtime class dictionary)
- ArenaType.FrontLinesGeometrySettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaType.FrontLinesGeometrySettings - **DECLARES_METHOD** -> ArenaType.FrontLinesGeometrySettings._readXmlFronts (Runtime class dictionary)
- ArenaType.GeometryType - **INHERITS** -> ArenaType._BonusTypeOverridesMixin (Runtime class __bases__)