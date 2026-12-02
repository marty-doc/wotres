# VehicleStickers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/VehicleStickers
- **Objects:** 272
- **Updated:** 2026-12-02 10:57:11

## Objects

### VehicleStickers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/VehicleStickers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "CGF", 
    "ClanStickerPack", 
    "ComponentStickers", 
    "CustomizationType", 
    "DEBUG_STICKER_TEXTURE", 
    "DamageFromShotDecoder", 
    "DamageSticker", 
    "DamageStickerData", 
    "DebugStickerPack", 
    "DecalType", 
    "DetachedTurretPartIndexes", 
    "DetachedTurretPartNames", 
    "EmblemStickerPack", 
    "FixedEmblemStickerPack", 
    "FixedInscriptionStickerPack", 
    "GUI_ITEM_TYPE", 
    "GenericComponents", 
    "GpuDecals", 
    "ILobbyContext", 
    "INVALID_EFFECT_INDEX", 
    "IS_EDITOR", 
    "InscriptionStickerPack", 
    "Insignia", 
    "InsigniaStickerPack", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "Math", 
    "ModelStickers", 
    "Outfit", 
    "PersonalNumStickerPack", 
    "SLOT_DEFAULT_ALLOWED_MODEL", 
    "SlotMarkerComponent", 
    "SlotTypes", 
    "StickerAttributes", 
    "StickerPack", 
    "TankNodeNames", 
    "TankPartIndexes", 
    "TankPartNames", 
    "VEHICLE_HIT_EFFECT", 
    "VehicleStickers", 
    "VehicleStickersSystem", 
    "_CounterParams", 
    "_INSIGNIA_LETTER", 
    "_PersonalNumberTexParams", 
    "_StickerSlotPair", 
    "_TextureParams", 
    "_getAccountRepository", 
    "_logger", 
    "absolute_import", 
    "cgf_network", 
    "chain", 
    "dependency", 
    "division", 
    "game_events", 
    "getEmissionParams", 
    "getItemByCompactDescr", 
    "imghdr", 
    "isUseDebugStickers", 
    "items", 
    "logging", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "resizeSegment", 
    "resolveDamageStickerPrefab", 
    "resolvePrefabStickerID", 
    "stricted_loading", 
    "typing", 
    "vehicle_composition", 
    "viewvalues", 
    "weakref", 
    "wrapped_options"
  ]
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.ClanStickerPack

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ALLOWED_PART_IDX", 
    "_ClanStickerPack__onClanEmblemLoaded", 
    "_NO_CLAN_ID", 
    "_isValidComponentIdx", 
    "_useTexture", 
    "attach", 
    "bind", 
    "lobbyContext", 
    "setClanId"
  ], 
  "bases": [
    "VehicleStickers.StickerPack"
  ]
}

**Additional Topics:** Clans and Team Play, Timers and Scheduling, Vehicles

### VehicleStickers.ClanStickerPack._ClanStickerPack__onClanEmblemLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, data, componentIdx, stickerModel, isDamaged)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ClanStickerPack"
}

**Additional Topics:** Clans and Team Play, Timers and Scheduling, Vehicles

### VehicleStickers.ClanStickerPack._isValidComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ClanStickerPack"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface, Timers and Scheduling

### VehicleStickers.ClanStickerPack._useTexture

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ClanStickerPack"
}

**Additional Topics:** Clans and Team Play, Localization and Text, Graphics and Rendering, Timers and Scheduling

### VehicleStickers.ClanStickerPack.attach

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ClanStickerPack"
}

**Additional Topics:** Clans and Team Play, Timers and Scheduling, Vehicles

### VehicleStickers.ClanStickerPack.bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIdx, componentSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ClanStickerPack"
}

**Additional Topics:** Clans and Team Play, Timers and Scheduling, Vehicles

### VehicleStickers.ClanStickerPack.setClanId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ClanStickerPack"
}

**Additional Topics:** Clans and Team Play, Timers and Scheduling, Vehicles

### VehicleStickers.ComponentStickers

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

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### VehicleStickers.CustomizationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Timers and Scheduling, Vehicles

### VehicleStickers.DEBUG_STICKER_TEXTURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/maps/vehicles/decals/player_stickers/cool/sticker_15.dds

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics, Graphics and Rendering, Timers and Scheduling

### VehicleStickers.DamageFromShotDecoder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ShotPoint", 
    "_ENCODED_SEGMENT_BITS", 
    "_PRIMARY_COLLISION_INDEX", 
    "collideHitPoint", 
    "convertComponentIndex", 
    "convertDynCollisionToParentCtx", 
    "encodeHitPoint", 
    "getNetworkIDFromEncodedHitPoint", 
    "getPartIndexByNetworkID", 
    "getPartName", 
    "hasDamaged", 
    "parseDamageStickerHitPoint", 
    "parseHitPoint", 
    "parseHitPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.DamageFromShotDecoder.ShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

ShotPoint(componentName, componentIdx, matrix, hitEffectCode, hitEffectGroup, isDynCollision, hitType, shellType, caliber, normal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Visual Effects, Entities and Components

### VehicleStickers.DamageFromShotDecoder.collideHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.DamageFromShotDecoder.convertComponentIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compIdx, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Timers and Scheduling

### VehicleStickers.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collisionRes, compIdx, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.DamageFromShotDecoder.encodeHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Networking and Protocols, Timers and Scheduling, Vehicles

### VehicleStickers.DamageFromShotDecoder.getPartIndexByNetworkID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, spaceID, networkID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Networking and Protocols, Timers and Scheduling, Vehicles

### VehicleStickers.DamageFromShotDecoder.getPartName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (partIndex, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.DamageFromShotDecoder.hasDamaged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleHitEffectCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.DamageFromShotDecoder.parseDamageStickerHitPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.DamageFromShotDecoder.parseHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.DamageFromShotDecoder.parseHitPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoints, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.DamageSticker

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

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.DamageStickerData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

DamageStickerData(componentIdx, segStart, segEnd, caliber, hitType, shellType)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "caliber", 
    "componentIdx", 
    "hitType", 
    "segEnd", 
    "segStart", 
    "shellType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Entities and Components, User Interface

### VehicleStickers.DamageStickerData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DamageStickerData"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.DamageStickerData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DamageStickerData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DamageStickerData"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.DamageStickerData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DamageStickerData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DamageStickerData"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.DamageStickerData.caliber

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.DamageStickerData"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.DamageStickerData.componentIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.DamageStickerData"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Timers and Scheduling

### VehicleStickers.DamageStickerData.hitType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.DamageStickerData"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.DamageStickerData.segEnd

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.DamageStickerData"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.DamageStickerData.segStart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.DamageStickerData"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.DamageStickerData.shellType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.DamageStickerData"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.DebugStickerPack

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ALLOWED_PART_IDX", 
    "_getStickerAttributes", 
    "_getStickerSize", 
    "bind", 
    "setClanId", 
    "setInsigniaRank"
  ], 
  "bases": [
    "VehicleStickers.StickerPack"
  ]
}

**Additional Topics:** Logging and Diagnostics, Timers and Scheduling, Vehicles

### VehicleStickers.DebugStickerPack._getStickerAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot, sticker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DebugStickerPack"
}

**Additional Topics:** Logging and Diagnostics, Timers and Scheduling, Vehicles, XML and Game Configuration

### VehicleStickers.DebugStickerPack._getStickerSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DebugStickerPack"
}

**Additional Topics:** Logging and Diagnostics, Timers and Scheduling, Vehicles

### VehicleStickers.DebugStickerPack.bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIdx, componentSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DebugStickerPack"
}

**Additional Topics:** Logging and Diagnostics, Timers and Scheduling, Vehicles

### VehicleStickers.DebugStickerPack.setClanId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DebugStickerPack"
}

**Additional Topics:** Clans and Team Play, Logging and Diagnostics, Timers and Scheduling, Vehicles

### VehicleStickers.DebugStickerPack.setInsigniaRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, insigniaRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DebugStickerPack"
}

**Additional Topics:** Logging and Diagnostics, Timers and Scheduling, Vehicles

### VehicleStickers.DecalType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "EMBLEM", 
    "INSCRIPTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Timers and Scheduling, Vehicles

### VehicleStickers.DetachedTurretPartIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "GUN", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### VehicleStickers.DetachedTurretPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DetachedTurretPartIndexes"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### VehicleStickers.DetachedTurretPartNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### VehicleStickers.DetachedTurretPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.DetachedTurretPartNames"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### VehicleStickers.EmblemStickerPack

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_ALLOWED_PART_IDX", 
    "_EmblemStickerPack__convertToParams", 
    "bind"
  ], 
  "bases": [
    "VehicleStickers.StickerPack"
  ]
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.EmblemStickerPack._EmblemStickerPack__convertToParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.EmblemStickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.EmblemStickerPack.bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIdx, componentSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.EmblemStickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.FixedEmblemStickerPack

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_ALLOWED_PART_IDX", 
    "_getDefaultParams", 
    "bind"
  ], 
  "bases": [
    "VehicleStickers.StickerPack"
  ]
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.FixedEmblemStickerPack._getDefaultParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stickerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.FixedEmblemStickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.FixedEmblemStickerPack.bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIdx, componentSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.FixedEmblemStickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.FixedInscriptionStickerPack

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_ALLOWED_PART_IDX", 
    "_getStickerAttributes", 
    "_getStickerSize"
  ], 
  "bases": [
    "VehicleStickers.FixedEmblemStickerPack"
  ]
}

**Additional Topics:** Vehicle Customization, Timers and Scheduling, Vehicles

### VehicleStickers.FixedInscriptionStickerPack._getStickerAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot, sticker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.FixedInscriptionStickerPack"
}

**Additional Topics:** Vehicle Customization, Timers and Scheduling, Vehicles, XML and Game Configuration

### VehicleStickers.FixedInscriptionStickerPack._getStickerSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.FixedInscriptionStickerPack"
}

**Additional Topics:** Vehicle Customization, Timers and Scheduling, Vehicles

### VehicleStickers.GUI_ITEM_TYPE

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

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Localization and Text, Timers and Scheduling

### VehicleStickers.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Localization and Text, Timers and Scheduling

### VehicleStickers.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, Timers and Scheduling

### VehicleStickers.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, Timers and Scheduling

### VehicleStickers.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ILobbyContext"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers.INVALID_EFFECT_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

255

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Visual Effects, Timers and Scheduling, Vehicles

### VehicleStickers.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.InscriptionStickerPack

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ALLOWED_PART_IDX", 
    "_convertToParams", 
    "_getStickerAttributes", 
    "_getStickerSize", 
    "bind"
  ], 
  "bases": [
    "VehicleStickers.StickerPack"
  ]
}

**Additional Topics:** Vehicle Customization, Timers and Scheduling, Vehicles

### VehicleStickers.InscriptionStickerPack._convertToParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.InscriptionStickerPack"
}

**Additional Topics:** Vehicle Customization, Timers and Scheduling, Vehicles

### VehicleStickers.InscriptionStickerPack._getStickerAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot, sticker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.InscriptionStickerPack"
}

**Additional Topics:** Vehicle Customization, Timers and Scheduling, Vehicles, XML and Game Configuration

### VehicleStickers.InscriptionStickerPack._getStickerSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.InscriptionStickerPack"
}

**Additional Topics:** Vehicle Customization, Timers and Scheduling, Vehicles

### VehicleStickers.InscriptionStickerPack.bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIdx, componentSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.InscriptionStickerPack"
}

**Additional Topics:** Vehicle Customization, Timers and Scheduling, Vehicles

### VehicleStickers.Insignia

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "Indexes", 
    "NodeNames", 
    "Types"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Insignia.Indexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Insignia"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Insignia.NodeNames

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Insignia"
}

**Additional Topics:** Timers and Scheduling, Vehicles, XML and Game Configuration

### VehicleStickers.Insignia.Types

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Insignia"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.InsigniaStickerPack

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ALLOWED_PART_IDX", 
    "_NO_INSIGNIA_RANK", 
    "_convertToCounter", 
    "_convertToInsignia", 
    "_getDefaultParams", 
    "_getStickerAttributes", 
    "_isValidComponentIdx", 
    "attach", 
    "bind", 
    "setInsigniaRank", 
    "update"
  ], 
  "bases": [
    "VehicleStickers.StickerPack"
  ]
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.InsigniaStickerPack._convertToCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.InsigniaStickerPack"
}

**Additional Topics:** Statistics and Analytics, Timers and Scheduling, Vehicles

### VehicleStickers.InsigniaStickerPack._convertToInsignia

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.InsigniaStickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.InsigniaStickerPack._getDefaultParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.InsigniaStickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.InsigniaStickerPack._getStickerAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot, sticker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.InsigniaStickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles, XML and Game Configuration

### VehicleStickers.InsigniaStickerPack._isValidComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.InsigniaStickerPack"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### VehicleStickers.InsigniaStickerPack.attach

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.InsigniaStickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.InsigniaStickerPack.bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIdx, componentSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.InsigniaStickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.InsigniaStickerPack.setInsigniaRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, insigniaRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.InsigniaStickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.InsigniaStickerPack.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.InsigniaStickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Timers and Scheduling, Vehicles

### VehicleStickers.ModelStickers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addDamageSticker", 
    "attachInsigniaSticker", 
    "attachStickers", 
    "bindReceiver", 
    "delDamageSticker", 
    "detachStickers", 
    "partIdx", 
    "partIdxOverriden", 
    "setAlpha", 
    "unbindReceiver", 
    "updateClanSticker", 
    "updateInsigniaSticker"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Timers and Scheduling, Vehicles

### VehicleStickers.ModelStickers.addDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stickerID, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ModelStickers"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.ModelStickers.attachInsigniaSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modelLink, partIdx, offsetToRootMatrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ModelStickers"
}

**Additional Topics:** Battle Modes and Scenarios, Timers and Scheduling, Vehicles

### VehicleStickers.ModelStickers.attachStickers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ModelStickers"
}

**Additional Topics:** Battle Modes and Scenarios, Timers and Scheduling, Vehicles

### VehicleStickers.ModelStickers.bindReceiver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, receiverId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ModelStickers"
}

**Additional Topics:** Battle Modes and Scenarios, Timers and Scheduling, Vehicles

### VehicleStickers.ModelStickers.delDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ModelStickers"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.ModelStickers.detachStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ModelStickers"
}

**Additional Topics:** Battle Modes and Scenarios, Timers and Scheduling, Vehicles

### VehicleStickers.ModelStickers.partIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.ModelStickers"
}

**Additional Topics:** Battle Modes and Scenarios, Timers and Scheduling, Vehicles

### VehicleStickers.ModelStickers.partIdxOverriden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.ModelStickers"
}

**Additional Topics:** Battle Modes and Scenarios, Timers and Scheduling, Vehicles

### VehicleStickers.ModelStickers.setAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stickersAlpha)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ModelStickers"
}

**Additional Topics:** Battle Modes and Scenarios, Timers and Scheduling, Vehicles

### VehicleStickers.ModelStickers.unbindReceiver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ModelStickers"
}

**Additional Topics:** Battle Modes and Scenarios, Timers and Scheduling, Vehicles

### VehicleStickers.ModelStickers.updateClanSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ModelStickers"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Timers and Scheduling, Vehicles

### VehicleStickers.ModelStickers.updateInsigniaSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.ModelStickers"
}

**Additional Topics:** Battle Modes and Scenarios, Timers and Scheduling, Vehicles

### VehicleStickers.Outfit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "_Outfit__getTypeRegions", 
    "_Outfit__itemsCounter", 
    "_Outfit__styleProgressionLevel", 
    "_Outfit__styleSerialNumber", 
    "_construct", 
    "_containers", 
    "_id", 
    "_originalCDT", 
    "_styleDescr", 
    "_validateVehicle", 
    "_vehicleCD", 
    "adjust", 
    "chassis", 
    "clear", 
    "containers", 
    "copy", 
    "customizationDisplayType", 
    "diff", 
    "discard", 
    "getContainer", 
    "gun", 
    "has", 
    "hull", 
    "id", 
    "invalidate", 
    "invalidateItemsCounter", 
    "isEmpty", 
    "isEqual", 
    "items", 
    "itemsCounter", 
    "itemsFull", 
    "misc", 
    "modelsSet", 
    "originalCustomizationDisplayType", 
    "pack", 
    "patch", 
    "progressionLevel", 
    "removePreview", 
    "removeStyle", 
    "serialNumber", 
    "setContainer", 
    "setProgressionLevel", 
    "setSerialNumber", 
    "slots", 
    "slotsData", 
    "style", 
    "turret", 
    "vehicleCD"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.HasStrCD"
  ]
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit._Outfit__getTypeRegions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit._construct

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit._validateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Security and Validation, Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.adjust

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles, Vehicle Physics and Movement

### VehicleStickers.Outfit.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.containers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.customizationDisplayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.diff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.discard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### VehicleStickers.Outfit.has

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.hull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Security and Validation, Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.invalidateItemsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Statistics and Analytics, Security and Validation, Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.isEqual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.itemsCounter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Statistics and Analytics, Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.itemsFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.misc

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.modelsSet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Battle Modes and Scenarios, Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.originalCustomizationDisplayType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.patch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.progressionLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Progression and Economy, Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.removePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** User Interface, Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.removeStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Vehicle Customization, Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.serialNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.setContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.setProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Progression and Economy, Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.setSerialNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.slots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.slotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.style

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Vehicle Customization, Timers and Scheduling, Vehicles

### VehicleStickers.Outfit.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### VehicleStickers.Outfit.vehicleCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.PersonalNumStickerPack

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ALLOWED_PART_IDX", 
    "_convertToParams", 
    "_getStickerSize", 
    "attach", 
    "bind"
  ], 
  "bases": [
    "VehicleStickers.StickerPack"
  ]
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.PersonalNumStickerPack._convertToParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.PersonalNumStickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.PersonalNumStickerPack._getStickerSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.PersonalNumStickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.PersonalNumStickerPack.attach

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.PersonalNumStickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.PersonalNumStickerPack.bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIdx, componentSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.PersonalNumStickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.SLOT_DEFAULT_ALLOWED_MODEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

default

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Timers and Scheduling, Vehicles

### VehicleStickers.SlotMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "slotName"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD, Timers and Scheduling

### VehicleStickers.SlotMarkerComponent.slotName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.SlotMarkerComponent"
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD, Timers and Scheduling

### VehicleStickers.SlotTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "FIXED_EMBLEM", 
    "FIXED_INSCRIPTION", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "INSIGNIA_ON_GUN", 
    "PLAYER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.StickerAttributes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "APPLY_TO_FABRIC", 
    "DOUBLESIDED", 
    "IS_INSCRIPTION", 
    "IS_MIRRORED", 
    "IS_UV_PROPORTIONAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Timers and Scheduling, Vehicles, XML and Game Configuration

### VehicleStickers.StickerPack

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ALLOWED_PART_IDX", 
    "_getStickerAttributes", 
    "_getStickerSize", 
    "_isValidComponentIdx", 
    "_useTexture", 
    "attach", 
    "bind", 
    "detach", 
    "getData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.StickerPack._getStickerAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot, sticker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.StickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles, XML and Game Configuration

### VehicleStickers.StickerPack._getStickerSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.StickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.StickerPack._isValidComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.StickerPack"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### VehicleStickers.StickerPack._useTexture

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.StickerPack"
}

**Additional Topics:** Localization and Text, Graphics and Rendering, Timers and Scheduling, Vehicles

### VehicleStickers.StickerPack.attach

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.StickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.StickerPack.bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIdx, componentSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.StickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.StickerPack.detach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIdx, stickerModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.StickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.StickerPack.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.StickerPack"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.TankNodeNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CHASSIS_MID_TRAIL", 
    "GUI", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL_FIRE_1", 
    "HULL_SWINGING", 
    "TRACK_LEFT_FRONT", 
    "TRACK_LEFT_MID", 
    "TRACK_LEFT_REAR", 
    "TRACK_LEFT_UP_FRONT", 
    "TRACK_LEFT_UP_REAR", 
    "TRACK_RIGHT_FRONT", 
    "TRACK_RIGHT_MID", 
    "TRACK_RIGHT_REAR", 
    "TRACK_RIGHT_UP_FRONT", 
    "TRACK_RIGHT_UP_REAR", 
    "TURRET_JOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Timers and Scheduling, XML and Game Configuration

### VehicleStickers.TankPartIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Timers and Scheduling

### VehicleStickers.TankPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.TankPartIndexes"
}

**Additional Topics:** Vehicles, Timers and Scheduling

### VehicleStickers.TankPartNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Timers and Scheduling

### VehicleStickers.TankPartNames.getActualNodeNameByPartName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.TankPartNames"
}

**Additional Topics:** Vehicles, Timers and Scheduling, XML and Game Configuration

### VehicleStickers.TankPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.TankPartNames"
}

**Additional Topics:** Vehicles, Timers and Scheduling

### VehicleStickers.VEHICLE_HIT_EFFECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ARMOR_NOT_PIERCED", 
    "ARMOR_PIERCED", 
    "ARMOR_PIERCED_DEVICE_DAMAGED", 
    "ARMOR_PIERCED_NO_DAMAGE", 
    "CRITICAL_HIT", 
    "FINAL_RICOCHET", 
    "INTERMEDIATE_RICOCHET", 
    "INVALID", 
    "MAX_CODE", 
    "PIERCED_DAMAGED_HITS", 
    "PIERCED_HITS", 
    "RICOCHETS", 
    "_GROUP_MAPPING", 
    "getEffectGroup"
  ], 
  "bases": []
}

**Additional Topics:** Visual Effects, Timers and Scheduling, Vehicles

### VehicleStickers.VEHICLE_HIT_EFFECT.getEffectGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitEffect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VEHICLE_HIT_EFFECT"
}

**Additional Topics:** Visual Effects, Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_VehicleStickers__addChildPartDamageSticker", 
    "_VehicleStickers__addDamageStickerGO", 
    "_VehicleStickers__addParametrizedDamageSticker", 
    "_VehicleStickers__delParametrizedDamageSticker", 
    "_VehicleStickers__getDamageStickerGoByNetworkId", 
    "_VehicleStickers__getInsigniaAttachNode", 
    "_VehicleStickers__getSlotGoByComponentIdx", 
    "_VehicleStickers__setAlpha", 
    "_VehicleStickers__setShow", 
    "_createComponentSlots", 
    "_createDebugStickerPacks", 
    "_createGunSlots", 
    "_createStickerPacks", 
    "_filterClanEmblems", 
    "_hasModelsSetClanSlots", 
    "_mtvm_original_createStickerPacks", 
    "addDamageSticker", 
    "alpha", 
    "attach", 
    "attachInsigniaReceiverStickers", 
    "bindReceiver", 
    "delDamageSticker", 
    "detach", 
    "getCurrentInsigniaRank", 
    "getStickerPack", 
    "processPendingDamageStickers", 
    "setClanID", 
    "setInsigniaRank", 
    "show", 
    "unbindReceiver"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers._VehicleStickers__addChildPartDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, stickerID, data, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers._VehicleStickers__addDamageStickerGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (code, stickerID, data, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers._VehicleStickers__addParametrizedDamageSticker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers._VehicleStickers__delParametrizedDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers._VehicleStickers__getDamageStickerGoByNetworkId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (code, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Damage and Destruction, Networking and Protocols, Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers._VehicleStickers__getInsigniaAttachNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, insigniaType, isDamaged, compoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Vehicles, XML and Game Configuration

### VehicleStickers.VehicleStickers._VehicleStickers__getSlotGoByComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers._VehicleStickers__setAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alpha)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers._VehicleStickers__setShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers._createComponentSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicleDesc, showEmblemsOnGun, modelsSet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers._createDebugStickerPacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDesc, outfit, insigniaRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Logging and Diagnostics, Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers._createGunSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicleDesc, modelsSet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers._createStickerPacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDesc, outfit, insigniaRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers._filterClanEmblems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Clans and Team Play, Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers._hasModelsSetClanSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicleDesc, modelsSet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers._mtvm_original_createStickerPacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDesc, outfit, insigniaRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers.addDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, stickerID, prefabEffIndex, data, collisionComponent, isCompositionReady, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers.alpha

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers.attach

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers.attachInsigniaReceiverStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclePart, modelLink, offsetToRootMatrix, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers.bindReceiver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx, receiverId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers.delDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers.detach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers.getCurrentInsigniaRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers.getStickerPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers.processPendingDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisionComponent, isCompositionReady)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Damage and Destruction, Platform and System Integration, Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers.setClanID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Clans and Team Play, Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers.setInsigniaRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, insigniaRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers.show

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickers.unbindReceiver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickersSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Reactions", 
    "ReceiverAccess", 
    "StickerActivated", 
    "StickerDeactivated", 
    "getReceiverId", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Platform and System Integration, Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickersSystem.getReceiverId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickersSystem"
}

**Additional Topics:** Platform and System Integration, Timers and Scheduling, Vehicles

### VehicleStickers.VehicleStickersSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.VehicleStickersSystem"
}

**Additional Topics:** Platform and System Integration, Timers and Scheduling, Vehicles

### VehicleStickers._CounterParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CounterParams(atlas, alphabet, mirror)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alphabet", 
    "atlas", 
    "mirror"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Statistics and Analytics, Timers and Scheduling, Vehicles

### VehicleStickers._CounterParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers._CounterParams"
}

**Additional Topics:** Statistics and Analytics, Timers and Scheduling, Vehicles

### VehicleStickers._CounterParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CounterParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers._CounterParams"
}

**Additional Topics:** Statistics and Analytics, Timers and Scheduling, Vehicles

### VehicleStickers._CounterParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CounterParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers._CounterParams"
}

**Additional Topics:** Statistics and Analytics, Timers and Scheduling, Vehicles

### VehicleStickers._CounterParams.alphabet

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._CounterParams"
}

**Additional Topics:** Statistics and Analytics, Timers and Scheduling, Vehicles

### VehicleStickers._CounterParams.atlas

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._CounterParams"
}

**Additional Topics:** Statistics and Analytics, Timers and Scheduling, Vehicles

### VehicleStickers._CounterParams.mirror

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._CounterParams"
}

**Additional Topics:** Statistics and Analytics, Timers and Scheduling, Vehicles

### VehicleStickers._INSIGNIA_LETTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

*

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers._PersonalNumberTexParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PersonalNumberTexParams(textureName, textureMap, text, fontMask, digitsCount)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "digitsCount", 
    "fontMask", 
    "text", 
    "textureMap", 
    "textureName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Localization and Text, Graphics and Rendering, Timers and Scheduling, Vehicles

### VehicleStickers._PersonalNumberTexParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers._PersonalNumberTexParams"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers._PersonalNumberTexParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PersonalNumberTexParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers._PersonalNumberTexParams"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers._PersonalNumberTexParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PersonalNumberTexParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers._PersonalNumberTexParams"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers._PersonalNumberTexParams.digitsCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._PersonalNumberTexParams"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers._PersonalNumberTexParams.fontMask

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._PersonalNumberTexParams"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers._PersonalNumberTexParams.text

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._PersonalNumberTexParams"
}

**Additional Topics:** Localization and Text, Timers and Scheduling, Vehicles

### VehicleStickers._PersonalNumberTexParams.textureMap

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._PersonalNumberTexParams"
}

**Additional Topics:** Localization and Text, Graphics and Rendering, Timers and Scheduling, Vehicles

### VehicleStickers._PersonalNumberTexParams.textureName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._PersonalNumberTexParams"
}

**Additional Topics:** Localization and Text, Graphics and Rendering, Timers and Scheduling, Vehicles

### VehicleStickers._StickerSlotPair

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_StickerSlotPair(componentSlot, stickerParams, emissionParams)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "componentSlot", 
    "emissionParams", 
    "stickerParams"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Timers and Scheduling

### VehicleStickers._StickerSlotPair._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers._StickerSlotPair"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers._StickerSlotPair._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _StickerSlotPair object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers._StickerSlotPair"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers._StickerSlotPair._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _StickerSlotPair object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers._StickerSlotPair"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers._StickerSlotPair.componentSlot

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._StickerSlotPair"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### VehicleStickers._StickerSlotPair.emissionParams

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._StickerSlotPair"
}

**Additional Topics:** Missions and Objectives, Timers and Scheduling, Vehicles

### VehicleStickers._StickerSlotPair.stickerParams

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._StickerSlotPair"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers._TextureParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TextureParams(textureName, bumpTextureName, mirror)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bumpTextureName", 
    "mirror", 
    "textureName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Localization and Text, Graphics and Rendering, Timers and Scheduling, Vehicles

### VehicleStickers._TextureParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers._TextureParams"
}

**Additional Topics:** Localization and Text, Graphics and Rendering, Timers and Scheduling, Vehicles

### VehicleStickers._TextureParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TextureParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers._TextureParams"
}

**Additional Topics:** Localization and Text, Graphics and Rendering, Timers and Scheduling, Vehicles

### VehicleStickers._TextureParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TextureParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers._TextureParams"
}

**Additional Topics:** Localization and Text, Graphics and Rendering, Timers and Scheduling, Vehicles

### VehicleStickers._TextureParams.bumpTextureName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._TextureParams"
}

**Additional Topics:** Localization and Text, Graphics and Rendering, Timers and Scheduling, Vehicles

### VehicleStickers._TextureParams.mirror

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._TextureParams"
}

**Additional Topics:** Localization and Text, Graphics and Rendering, Timers and Scheduling, Vehicles

### VehicleStickers._TextureParams.textureName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._TextureParams"
}

**Additional Topics:** Localization and Text, Graphics and Rendering, Timers and Scheduling, Vehicles

### VehicleStickers._getAccountRepository

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics, Timers and Scheduling, Vehicles

### VehicleStickers.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.chain"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleStickers.chain"
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.getEmissionParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Timers and Scheduling, Vehicles

### VehicleStickers.getItemByCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.isUseDebugStickers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Timers and Scheduling, Vehicles

### VehicleStickers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.resizeSegment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (segStart, segEnd, segLength)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.resolveDamageStickerPrefab

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prefabEffIndex, hitType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Vehicles

### VehicleStickers.resolvePrefabStickerID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prefabEffIndex, hitType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling, Vehicles

### VehicleStickers.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Timers and Scheduling, Vehicles

## Relationships

- VehicleStickers - **IMPORTS** -> cgf_network (Runtime module namespace reference)
- VehicleStickers - **IMPORTS** -> GpuDecals (Runtime module namespace reference)
- VehicleStickers.DetachedTurretPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleStickers.DetachedTurretPartNames - **DECLARES_METHOD** -> VehicleStickers.DetachedTurretPartNames.getIdx (Runtime class dictionary)
- VehicleStickers.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleStickers.chain - **DECLARES_METHOD** -> VehicleStickers.chain.from_iterable (Runtime class dictionary)
- VehicleStickers.chain - **DECLARES_METHOD** -> VehicleStickers.chain.next (Runtime class dictionary)
- VehicleStickers.FixedEmblemStickerPack - **INHERITS** -> VehicleStickers.StickerPack (Runtime class __bases__)
- VehicleStickers.FixedEmblemStickerPack - **DECLARES_METHOD** -> VehicleStickers.FixedEmblemStickerPack.bind (Runtime class dictionary)
- VehicleStickers.FixedEmblemStickerPack - **DECLARES_METHOD** -> VehicleStickers.FixedEmblemStickerPack._getDefaultParams (Runtime class dictionary)
- VehicleStickers.DamageSticker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleStickers.VehicleStickersSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- VehicleStickers.VehicleStickersSystem - **DECLARES_METHOD** -> VehicleStickers.VehicleStickersSystem.getReceiverId (Runtime class dictionary)
- VehicleStickers.VehicleStickersSystem - **DECLARES_METHOD** -> VehicleStickers.VehicleStickersSystem.update (Runtime class dictionary)
- VehicleStickers.TankNodeNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleStickers.Outfit - **INHERITS** -> gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.setContainer (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.invalidate (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.setSerialNumber (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.invalidateItemsCounter (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_PROPERTY** -> VehicleStickers.Outfit.misc (Runtime property descriptor)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.diff (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.slots (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_PROPERTY** -> VehicleStickers.Outfit.id (Runtime property descriptor)
- VehicleStickers.Outfit - **DECLARES_PROPERTY** -> VehicleStickers.Outfit.style (Runtime property descriptor)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit._validateVehicle (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit._construct (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_PROPERTY** -> VehicleStickers.Outfit.turret (Runtime property descriptor)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.getContainer (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.isEmpty (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.removePreview (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_PROPERTY** -> VehicleStickers.Outfit.vehicleCD (Runtime property descriptor)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.has (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.containers (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.customizationDisplayType (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_PROPERTY** -> VehicleStickers.Outfit.itemsCounter (Runtime property descriptor)
- VehicleStickers.Outfit - **DECLARES_PROPERTY** -> VehicleStickers.Outfit.hull (Runtime property descriptor)
- VehicleStickers.Outfit - **DECLARES_PROPERTY** -> VehicleStickers.Outfit.chassis (Runtime property descriptor)
- VehicleStickers.Outfit - **DECLARES_PROPERTY** -> VehicleStickers.Outfit.modelsSet (Runtime property descriptor)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.copy (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_PROPERTY** -> VehicleStickers.Outfit.progressionLevel (Runtime property descriptor)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.items (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.clear (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_PROPERTY** -> VehicleStickers.Outfit.serialNumber (Runtime property descriptor)
- VehicleStickers.Outfit - **DECLARES_PROPERTY** -> VehicleStickers.Outfit.gun (Runtime property descriptor)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.patch (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.adjust (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.removeStyle (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.setProgressionLevel (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.slotsData (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.isEqual (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.discard (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.itemsFull (Runtime class dictionary)
- VehicleStickers.Outfit - **DECLARES_PROPERTY** -> VehicleStickers.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- VehicleStickers.Outfit - **DECLARES_METHOD** -> VehicleStickers.Outfit.pack (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> VehicleStickers.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> VehicleStickers.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> VehicleStickers.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> VehicleStickers.DamageFromShotDecoder.ShotPoint (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> VehicleStickers.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> VehicleStickers.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> VehicleStickers.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> VehicleStickers.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> VehicleStickers.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> VehicleStickers.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> VehicleStickers.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> VehicleStickers.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- VehicleStickers._PersonalNumberTexParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- VehicleStickers._PersonalNumberTexParams - **DECLARES_METHOD** -> VehicleStickers._PersonalNumberTexParams._make (Runtime class dictionary)
- VehicleStickers._PersonalNumberTexParams - **DECLARES_PROPERTY** -> VehicleStickers._PersonalNumberTexParams.text (Runtime property descriptor)
- VehicleStickers._PersonalNumberTexParams - **DECLARES_METHOD** -> VehicleStickers._PersonalNumberTexParams._replace (Runtime class dictionary)
- VehicleStickers._PersonalNumberTexParams - **DECLARES_METHOD** -> VehicleStickers._PersonalNumberTexParams._asdict (Runtime class dictionary)
- VehicleStickers._PersonalNumberTexParams - **DECLARES_PROPERTY** -> VehicleStickers._PersonalNumberTexParams.fontMask (Runtime property descriptor)
- VehicleStickers._PersonalNumberTexParams - **DECLARES_PROPERTY** -> VehicleStickers._PersonalNumberTexParams.textureName (Runtime property descriptor)
- VehicleStickers._PersonalNumberTexParams - **DECLARES_PROPERTY** -> VehicleStickers._PersonalNumberTexParams.textureMap (Runtime property descriptor)
- VehicleStickers._PersonalNumberTexParams - **DECLARES_PROPERTY** -> VehicleStickers._PersonalNumberTexParams.digitsCount (Runtime property descriptor)
- VehicleStickers - **IMPORTS** -> Math (Runtime module namespace reference)
- VehicleStickers._TextureParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- VehicleStickers._TextureParams - **DECLARES_METHOD** -> VehicleStickers._TextureParams._make (Runtime class dictionary)
- VehicleStickers._TextureParams - **DECLARES_PROPERTY** -> VehicleStickers._TextureParams.textureName (Runtime property descriptor)
- VehicleStickers._TextureParams - **DECLARES_METHOD** -> VehicleStickers._TextureParams._replace (Runtime class dictionary)
- VehicleStickers._TextureParams - **DECLARES_METHOD** -> VehicleStickers._TextureParams._asdict (Runtime class dictionary)
- VehicleStickers._TextureParams - **DECLARES_PROPERTY** -> VehicleStickers._TextureParams.bumpTextureName (Runtime property descriptor)
- VehicleStickers._TextureParams - **DECLARES_PROPERTY** -> VehicleStickers._TextureParams.mirror (Runtime property descriptor)
- VehicleStickers.PersonalNumStickerPack - **INHERITS** -> VehicleStickers.StickerPack (Runtime class __bases__)
- VehicleStickers.PersonalNumStickerPack - **DECLARES_METHOD** -> VehicleStickers.PersonalNumStickerPack.attach (Runtime class dictionary)
- VehicleStickers.PersonalNumStickerPack - **DECLARES_METHOD** -> VehicleStickers.PersonalNumStickerPack._convertToParams (Runtime class dictionary)
- VehicleStickers.PersonalNumStickerPack - **DECLARES_METHOD** -> VehicleStickers.PersonalNumStickerPack._getStickerSize (Runtime class dictionary)
- VehicleStickers.PersonalNumStickerPack - **DECLARES_METHOD** -> VehicleStickers.PersonalNumStickerPack.bind (Runtime class dictionary)
- VehicleStickers.SlotMarkerComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- VehicleStickers.SlotMarkerComponent - **DECLARES_PROPERTY** -> VehicleStickers.SlotMarkerComponent.slotName (Runtime property descriptor)
- VehicleStickers._CounterParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- VehicleStickers._CounterParams - **DECLARES_METHOD** -> VehicleStickers._CounterParams._make (Runtime class dictionary)
- VehicleStickers._CounterParams - **DECLARES_PROPERTY** -> VehicleStickers._CounterParams.alphabet (Runtime property descriptor)
- VehicleStickers._CounterParams - **DECLARES_METHOD** -> VehicleStickers._CounterParams._replace (Runtime class dictionary)
- VehicleStickers._CounterParams - **DECLARES_METHOD** -> VehicleStickers._CounterParams._asdict (Runtime class dictionary)
- VehicleStickers._CounterParams - **DECLARES_PROPERTY** -> VehicleStickers._CounterParams.mirror (Runtime property descriptor)
- VehicleStickers._CounterParams - **DECLARES_PROPERTY** -> VehicleStickers._CounterParams.atlas (Runtime property descriptor)
- VehicleStickers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- VehicleStickers.ClanStickerPack - **INHERITS** -> VehicleStickers.StickerPack (Runtime class __bases__)
- VehicleStickers.ClanStickerPack - **DECLARES_METHOD** -> VehicleStickers.ClanStickerPack.bind (Runtime class dictionary)
- VehicleStickers.ClanStickerPack - **DECLARES_METHOD** -> VehicleStickers.ClanStickerPack.setClanId (Runtime class dictionary)
- VehicleStickers.ClanStickerPack - **DECLARES_METHOD** -> VehicleStickers.ClanStickerPack.attach (Runtime class dictionary)
- VehicleStickers.ClanStickerPack - **DECLARES_METHOD** -> VehicleStickers.ClanStickerPack._isValidComponentIdx (Runtime class dictionary)
- VehicleStickers.ClanStickerPack - **DECLARES_METHOD** -> VehicleStickers.ClanStickerPack._useTexture (Runtime class dictionary)
- VehicleStickers.ClanStickerPack - **DECLARES_METHOD** -> VehicleStickers.ClanStickerPack._ClanStickerPack__onClanEmblemLoaded (Runtime class dictionary)
- VehicleStickers - **IMPORTS** -> CGF (Runtime module namespace reference)
- VehicleStickers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- VehicleStickers.FixedInscriptionStickerPack - **INHERITS** -> VehicleStickers.FixedEmblemStickerPack (Runtime class __bases__)
- VehicleStickers.FixedInscriptionStickerPack - **DECLARES_METHOD** -> VehicleStickers.FixedInscriptionStickerPack._getStickerSize (Runtime class dictionary)
- VehicleStickers.FixedInscriptionStickerPack - **DECLARES_METHOD** -> VehicleStickers.FixedInscriptionStickerPack._getStickerAttributes (Runtime class dictionary)
- VehicleStickers.DetachedTurretPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleStickers.DetachedTurretPartIndexes - **DECLARES_METHOD** -> VehicleStickers.DetachedTurretPartIndexes.getName (Runtime class dictionary)
- VehicleStickers.DebugStickerPack - **INHERITS** -> VehicleStickers.StickerPack (Runtime class __bases__)
- VehicleStickers.DebugStickerPack - **DECLARES_METHOD** -> VehicleStickers.DebugStickerPack.setClanId (Runtime class dictionary)
- VehicleStickers.DebugStickerPack - **DECLARES_METHOD** -> VehicleStickers.DebugStickerPack._getStickerSize (Runtime class dictionary)
- VehicleStickers.DebugStickerPack - **DECLARES_METHOD** -> VehicleStickers.DebugStickerPack._getStickerAttributes (Runtime class dictionary)
- VehicleStickers.DebugStickerPack - **DECLARES_METHOD** -> VehicleStickers.DebugStickerPack.bind (Runtime class dictionary)
- VehicleStickers.DebugStickerPack - **DECLARES_METHOD** -> VehicleStickers.DebugStickerPack.setInsigniaRank (Runtime class dictionary)
- VehicleStickers - **IMPORTS** -> typing (Runtime module namespace reference)
- VehicleStickers - **IMPORTS** -> vehicle_systems.vehicle_composition (Runtime module namespace reference)
- VehicleStickers.VEHICLE_HIT_EFFECT - **DECLARES_METHOD** -> VehicleStickers.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)
- VehicleStickers - **IMPORTS** -> math (Runtime module namespace reference)
- VehicleStickers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- VehicleStickers.VehicleStickers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers._VehicleStickers__addChildPartDamageSticker (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers.setClanID (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers.processPendingDamageStickers (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers._mtvm_original_createStickerPacks (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_PROPERTY** -> VehicleStickers.VehicleStickers.show (Runtime property descriptor)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers._VehicleStickers__getInsigniaAttachNode (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers._VehicleStickers__addParametrizedDamageSticker (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers._VehicleStickers__getDamageStickerGoByNetworkId (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers.delDamageSticker (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers._createGunSlots (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers._VehicleStickers__setAlpha (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_PROPERTY** -> VehicleStickers.VehicleStickers.alpha (Runtime property descriptor)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers.detach (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers.getStickerPack (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers._VehicleStickers__addDamageStickerGO (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers.addDamageSticker (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers._filterClanEmblems (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers.bindReceiver (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers._createDebugStickerPacks (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers._createComponentSlots (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers._VehicleStickers__getSlotGoByComponentIdx (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers.unbindReceiver (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers.getCurrentInsigniaRank (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers.attach (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers._VehicleStickers__delParametrizedDamageSticker (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers._createStickerPacks (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers.attachInsigniaReceiverStickers (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers.setInsigniaRank (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers._hasModelsSetClanSlots (Runtime class dictionary)
- VehicleStickers.VehicleStickers - **DECLARES_METHOD** -> VehicleStickers.VehicleStickers._VehicleStickers__setShow (Runtime class dictionary)
- VehicleStickers._StickerSlotPair - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- VehicleStickers._StickerSlotPair - **DECLARES_PROPERTY** -> VehicleStickers._StickerSlotPair.emissionParams (Runtime property descriptor)
- VehicleStickers._StickerSlotPair - **DECLARES_METHOD** -> VehicleStickers._StickerSlotPair._make (Runtime class dictionary)
- VehicleStickers._StickerSlotPair - **DECLARES_PROPERTY** -> VehicleStickers._StickerSlotPair.stickerParams (Runtime property descriptor)
- VehicleStickers._StickerSlotPair - **DECLARES_PROPERTY** -> VehicleStickers._StickerSlotPair.componentSlot (Runtime property descriptor)
- VehicleStickers._StickerSlotPair - **DECLARES_METHOD** -> VehicleStickers._StickerSlotPair._replace (Runtime class dictionary)
- VehicleStickers._StickerSlotPair - **DECLARES_METHOD** -> VehicleStickers._StickerSlotPair._asdict (Runtime class dictionary)
- VehicleStickers - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- VehicleStickers - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- VehicleStickers.StickerAttributes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleStickers.StickerPack - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleStickers.StickerPack - **DECLARES_METHOD** -> VehicleStickers.StickerPack.detach (Runtime class dictionary)
- VehicleStickers.StickerPack - **DECLARES_METHOD** -> VehicleStickers.StickerPack._isValidComponentIdx (Runtime class dictionary)
- VehicleStickers.StickerPack - **DECLARES_METHOD** -> VehicleStickers.StickerPack.bind (Runtime class dictionary)
- VehicleStickers.StickerPack - **DECLARES_METHOD** -> VehicleStickers.StickerPack._getStickerSize (Runtime class dictionary)
- VehicleStickers.StickerPack - **DECLARES_METHOD** -> VehicleStickers.StickerPack.attach (Runtime class dictionary)
- VehicleStickers.StickerPack - **DECLARES_METHOD** -> VehicleStickers.StickerPack._getStickerAttributes (Runtime class dictionary)
- VehicleStickers.StickerPack - **DECLARES_METHOD** -> VehicleStickers.StickerPack.getData (Runtime class dictionary)
- VehicleStickers.StickerPack - **DECLARES_METHOD** -> VehicleStickers.StickerPack._useTexture (Runtime class dictionary)
- VehicleStickers.TankPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleStickers.TankPartNames - **DECLARES_METHOD** -> VehicleStickers.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- VehicleStickers.TankPartNames - **DECLARES_METHOD** -> VehicleStickers.TankPartNames.getIdx (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.getCredentials (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.getRegionCode (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.getServerSettings (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_PROPERTY** -> VehicleStickers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.setCredentials (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.update (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.setServerSettings (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.clear (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- VehicleStickers.ILobbyContext - **DECLARES_PROPERTY** -> VehicleStickers.ILobbyContext.collectUiStats (Runtime property descriptor)
- VehicleStickers.ILobbyContext - **DECLARES_METHOD** -> VehicleStickers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- VehicleStickers.TankPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleStickers.TankPartIndexes - **DECLARES_METHOD** -> VehicleStickers.TankPartIndexes.getName (Runtime class dictionary)
- VehicleStickers.ComponentStickers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleStickers.ModelStickers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleStickers.ModelStickers - **DECLARES_METHOD** -> VehicleStickers.ModelStickers.bindReceiver (Runtime class dictionary)
- VehicleStickers.ModelStickers - **DECLARES_PROPERTY** -> VehicleStickers.ModelStickers.partIdxOverriden (Runtime property descriptor)
- VehicleStickers.ModelStickers - **DECLARES_METHOD** -> VehicleStickers.ModelStickers.attachStickers (Runtime class dictionary)
- VehicleStickers.ModelStickers - **DECLARES_METHOD** -> VehicleStickers.ModelStickers.updateClanSticker (Runtime class dictionary)
- VehicleStickers.ModelStickers - **DECLARES_METHOD** -> VehicleStickers.ModelStickers.detachStickers (Runtime class dictionary)
- VehicleStickers.ModelStickers - **DECLARES_METHOD** -> VehicleStickers.ModelStickers.delDamageSticker (Runtime class dictionary)
- VehicleStickers.ModelStickers - **DECLARES_METHOD** -> VehicleStickers.ModelStickers.unbindReceiver (Runtime class dictionary)
- VehicleStickers.ModelStickers - **DECLARES_METHOD** -> VehicleStickers.ModelStickers.setAlpha (Runtime class dictionary)
- VehicleStickers.ModelStickers - **DECLARES_METHOD** -> VehicleStickers.ModelStickers.addDamageSticker (Runtime class dictionary)
- VehicleStickers.ModelStickers - **DECLARES_METHOD** -> VehicleStickers.ModelStickers.attachInsigniaSticker (Runtime class dictionary)
- VehicleStickers.ModelStickers - **DECLARES_METHOD** -> VehicleStickers.ModelStickers.updateInsigniaSticker (Runtime class dictionary)
- VehicleStickers.ModelStickers - **DECLARES_PROPERTY** -> VehicleStickers.ModelStickers.partIdx (Runtime property descriptor)
- VehicleStickers.EmblemStickerPack - **INHERITS** -> VehicleStickers.StickerPack (Runtime class __bases__)
- VehicleStickers.EmblemStickerPack - **DECLARES_METHOD** -> VehicleStickers.EmblemStickerPack.bind (Runtime class dictionary)
- VehicleStickers.EmblemStickerPack - **DECLARES_METHOD** -> VehicleStickers.EmblemStickerPack._EmblemStickerPack__convertToParams (Runtime class dictionary)
- VehicleStickers.SlotTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleStickers.Insignia - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleStickers.Insignia - **DECLARES_METHOD** -> VehicleStickers.Insignia.NodeNames (Runtime class dictionary)
- VehicleStickers.Insignia - **DECLARES_METHOD** -> VehicleStickers.Insignia.Types (Runtime class dictionary)
- VehicleStickers.Insignia - **DECLARES_METHOD** -> VehicleStickers.Insignia.Indexes (Runtime class dictionary)
- VehicleStickers.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleStickers.InscriptionStickerPack - **INHERITS** -> VehicleStickers.StickerPack (Runtime class __bases__)
- VehicleStickers.InscriptionStickerPack - **DECLARES_METHOD** -> VehicleStickers.InscriptionStickerPack._convertToParams (Runtime class dictionary)
- VehicleStickers.InscriptionStickerPack - **DECLARES_METHOD** -> VehicleStickers.InscriptionStickerPack._getStickerSize (Runtime class dictionary)
- VehicleStickers.InscriptionStickerPack - **DECLARES_METHOD** -> VehicleStickers.InscriptionStickerPack._getStickerAttributes (Runtime class dictionary)
- VehicleStickers.InscriptionStickerPack - **DECLARES_METHOD** -> VehicleStickers.InscriptionStickerPack.bind (Runtime class dictionary)
- VehicleStickers - **IMPORTS** -> logging (Runtime module namespace reference)
- VehicleStickers.DecalType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleStickers - **IMPORTS** -> wrapped_options (Runtime module namespace reference)
- VehicleStickers - **IMPORTS** -> items (Runtime module namespace reference)
- VehicleStickers - **IMPORTS** -> imghdr (Runtime module namespace reference)
- VehicleStickers - **IMPORTS** -> math_utils (Runtime module namespace reference)
- VehicleStickers.DamageStickerData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- VehicleStickers.DamageStickerData - **DECLARES_PROPERTY** -> VehicleStickers.DamageStickerData.caliber (Runtime property descriptor)
- VehicleStickers.DamageStickerData - **DECLARES_METHOD** -> VehicleStickers.DamageStickerData._make (Runtime class dictionary)
- VehicleStickers.DamageStickerData - **DECLARES_PROPERTY** -> VehicleStickers.DamageStickerData.segStart (Runtime property descriptor)
- VehicleStickers.DamageStickerData - **DECLARES_METHOD** -> VehicleStickers.DamageStickerData._asdict (Runtime class dictionary)
- VehicleStickers.DamageStickerData - **DECLARES_PROPERTY** -> VehicleStickers.DamageStickerData.componentIdx (Runtime property descriptor)
- VehicleStickers.DamageStickerData - **DECLARES_METHOD** -> VehicleStickers.DamageStickerData._replace (Runtime class dictionary)
- VehicleStickers.DamageStickerData - **DECLARES_PROPERTY** -> VehicleStickers.DamageStickerData.segEnd (Runtime property descriptor)
- VehicleStickers.DamageStickerData - **DECLARES_PROPERTY** -> VehicleStickers.DamageStickerData.hitType (Runtime property descriptor)
- VehicleStickers.DamageStickerData - **DECLARES_PROPERTY** -> VehicleStickers.DamageStickerData.shellType (Runtime property descriptor)
- VehicleStickers - **IMPORTS** -> weakref (Runtime module namespace reference)
- VehicleStickers - **IMPORTS** -> vehicle_systems.stricted_loading (Runtime module namespace reference)
- VehicleStickers - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- VehicleStickers.InsigniaStickerPack - **INHERITS** -> VehicleStickers.StickerPack (Runtime class __bases__)
- VehicleStickers.InsigniaStickerPack - **DECLARES_METHOD** -> VehicleStickers.InsigniaStickerPack._isValidComponentIdx (Runtime class dictionary)
- VehicleStickers.InsigniaStickerPack - **DECLARES_METHOD** -> VehicleStickers.InsigniaStickerPack.bind (Runtime class dictionary)
- VehicleStickers.InsigniaStickerPack - **DECLARES_METHOD** -> VehicleStickers.InsigniaStickerPack._getDefaultParams (Runtime class dictionary)
- VehicleStickers.InsigniaStickerPack - **DECLARES_METHOD** -> VehicleStickers.InsigniaStickerPack._convertToCounter (Runtime class dictionary)
- VehicleStickers.InsigniaStickerPack - **DECLARES_METHOD** -> VehicleStickers.InsigniaStickerPack.update (Runtime class dictionary)
- VehicleStickers.InsigniaStickerPack - **DECLARES_METHOD** -> VehicleStickers.InsigniaStickerPack.attach (Runtime class dictionary)
- VehicleStickers.InsigniaStickerPack - **DECLARES_METHOD** -> VehicleStickers.InsigniaStickerPack._getStickerAttributes (Runtime class dictionary)
- VehicleStickers.InsigniaStickerPack - **DECLARES_METHOD** -> VehicleStickers.InsigniaStickerPack._convertToInsignia (Runtime class dictionary)
- VehicleStickers.InsigniaStickerPack - **DECLARES_METHOD** -> VehicleStickers.InsigniaStickerPack.setInsigniaRank (Runtime class dictionary)
- VehicleStickers - **IMPORTS** -> cgf_modules.game_events (Runtime module namespace reference)