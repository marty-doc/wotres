# cgf_components.visual_effect_component_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/cgf_components.visual_effect_component_manager
- **Objects:** 45
- **Updated:** 2026-12-02 10:57:56

## Objects

### cgf_components.visual_effect_component_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/visual_effect_component_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CONTOUR", 
    "DamageFromShotDecoder", 
    "GenericComponents", 
    "HighlightComponent", 
    "INVALID_EFFECT_INDEX", 
    "ISettingsCore", 
    "ImpactZoneComponent", 
    "KillCamVisualEffectComponentSystem", 
    "TankPartIndexes", 
    "Triggers", 
    "absolute_import", 
    "dependency", 
    "vehicles"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.visual_effect_component_manager.CONTOUR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CONTOUR_IMPENETRABLE_ZONE", 
    "CONTOUR_PENETRABLE_ZONE", 
    "ENHANCED_CONTOUR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder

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

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.ShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

ShotPoint(componentName, componentIdx, matrix, hitEffectCode, hitEffectGroup, isDynCollision, hitType, shellType, caliber, normal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Entities and Components, Equipment and Consumables

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.collideHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.convertComponentIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compIdx, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collisionRes, compIdx, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.encodeHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.getPartIndexByNetworkID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, spaceID, networkID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.getPartName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (partIndex, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.hasDamaged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleHitEffectCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.parseDamageStickerHitPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.parseHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.parseHitPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoints, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.visual_effect_component_manager.HighlightComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "color", 
    "colorIndex", 
    "domain", 
    "drawerMode", 
    "editorTitle", 
    "group", 
    "groupName", 
    "overridenHighlightModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.visual_effect_component_manager.INVALID_EFFECT_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

255

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.visual_effect_component_manager.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.visual_effect_component_manager.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.visual_effect_component_manager.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.visual_effect_component_manager.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.visual_effect_component_manager.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.visual_effect_component_manager.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.visual_effect_component_manager.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.visual_effect_component_manager.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.visual_effect_component_manager.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.visual_effect_component_manager.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.visual_effect_component_manager.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.visual_effect_component_manager.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.visual_effect_component_manager.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.visual_effect_component_manager.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.visual_effect_component_manager.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.visual_effect_component_manager.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.visual_effect_component_manager.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### cgf_components.visual_effect_component_manager.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.visual_effect_component_manager.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.visual_effect_component_manager.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.visual_effect_component_manager.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.visual_effect_component_manager.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.visual_effect_component_manager.ImpactZoneComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.visual_effect_component_manager.KillCamVisualEffectComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "HighlightActivated", 
    "HighlightDeactivated", 
    "ImpactZoneActivated", 
    "ModelAccess", 
    "Reactions", 
    "_KillCamVisualEffectComponentSystem__settingsCore", 
    "_KillCamVisualEffectComponentSystem__triggerReaction", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.visual_effect_component_manager.KillCamVisualEffectComponentSystem._KillCamVisualEffectComponentSystem__triggerReaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.KillCamVisualEffectComponentSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.visual_effect_component_manager.KillCamVisualEffectComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.KillCamVisualEffectComponentSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.visual_effect_component_manager.TankPartIndexes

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### cgf_components.visual_effect_component_manager.TankPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.visual_effect_component_manager.TankPartIndexes"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

## Relationships

- cgf_components.visual_effect_component_manager - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- cgf_components.visual_effect_component_manager.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.ISettingsCore.clearStorages (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.visual_effect_component_manager.ISettingsCore.isReady (Runtime property descriptor)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.ISettingsCore.revertSettings (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.ISettingsCore.applySetting (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.ISettingsCore.fini (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.ISettingsCore.applyStorages (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.visual_effect_component_manager.ISettingsCore.interfaceScale (Runtime property descriptor)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.ISettingsCore.packSettings (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.ISettingsCore.isSettingChanged (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.ISettingsCore.clear (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.visual_effect_component_manager.ISettingsCore.serverSettings (Runtime property descriptor)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.ISettingsCore.init (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.ISettingsCore.previewSetting (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.ISettingsCore.getSetting (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.ISettingsCore.getApplyMethod (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.visual_effect_component_manager.ISettingsCore.storages (Runtime property descriptor)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_PROPERTY** -> cgf_components.visual_effect_component_manager.ISettingsCore.options (Runtime property descriptor)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.ISettingsCore.applySettings (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.ISettingsCore.confirmChanges (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ImpactZoneComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.visual_effect_component_manager.KillCamVisualEffectComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.visual_effect_component_manager.KillCamVisualEffectComponentSystem - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.KillCamVisualEffectComponentSystem.update (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.KillCamVisualEffectComponentSystem - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.KillCamVisualEffectComponentSystem._KillCamVisualEffectComponentSystem__triggerReaction (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.HighlightComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.visual_effect_component_manager - **IMPORTS** -> Triggers (Runtime module namespace reference)
- cgf_components.visual_effect_component_manager - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.visual_effect_component_manager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- cgf_components.visual_effect_component_manager.TankPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.visual_effect_component_manager.TankPartIndexes - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.TankPartIndexes.getName (Runtime class dictionary)
- cgf_components.visual_effect_component_manager - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.DamageFromShotDecoder.ShotPoint (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder - **DECLARES_METHOD** -> cgf_components.visual_effect_component_manager.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.CONTOUR - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- cgf_components.visual_effect_component_manager - **IMPORTS** -> BigWorld (Runtime module namespace reference)