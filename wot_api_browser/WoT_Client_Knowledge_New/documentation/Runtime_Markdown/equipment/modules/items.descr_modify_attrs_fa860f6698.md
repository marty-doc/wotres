# items.descr_modify_attrs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.descr_modify_attrs
- **Objects:** 58
- **Updated:** 2026-12-02 11:20:13

## Objects

### items.descr_modify_attrs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/descr_modify_attrs.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "APPLIERS", 
    "AttrDict", 
    "DESCR_MODIFY_ATTRS_ALLOWED", 
    "DESCR_MODIFY_ATTRS_TYPE", 
    "DESCR_MODIFY_ATTR_PREFIX", 
    "EngineWrapper", 
    "GunWrapper", 
    "HP_TO_WATTS", 
    "IS_ARRAY", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "ItemWrapper", 
    "KMH_TO_MS", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_WARNING", 
    "MERGERS", 
    "MODIFIER_TYPE", 
    "MS_TO_KMH", 
    "TYPE_CHECKING", 
    "TurretWrapper", 
    "VehDescrWrapper", 
    "XPhysics", 
    "absolute_import", 
    "applyDescrModifyAttrs", 
    "applyMergedDescrModifyAttrs", 
    "armorSpallProcessor", 
    "arrayItemApplyerDegrees", 
    "atan", 
    "cached_property", 
    "cached_property_namedtuple", 
    "chassisRotationSpeedDegrees", 
    "checkAttrName", 
    "copy", 
    "customValueProcessors", 
    "degrees", 
    "division", 
    "enginePowerProcessor", 
    "getAttrValue", 
    "gunPitchLimitsNameMap", 
    "gunPitchLimitsProcessor", 
    "gunTurretYawLimitsDegrees", 
    "inspect", 
    "iteritems", 
    "lrange", 
    "maxSpeedBackProcesser", 
    "maxSpeedForwardProcesser", 
    "mergeDescrModifyAttrs", 
    "opOrder", 
    "parseValue", 
    "partial", 
    "processValue", 
    "proxy", 
    "radians", 
    "shotSpeedProcessor", 
    "tan", 
    "xrange"
  ]
}

### items.descr_modify_attrs.AttrDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

### items.descr_modify_attrs.DESCR_MODIFY_ATTR_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

descrAttrs/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### items.descr_modify_attrs.EngineWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setSpeedLimits"
  ], 
  "bases": [
    "items.descr_modify_attrs.ItemWrapper"
  ]
}

### items.descr_modify_attrs.EngineWrapper.setSpeedLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.descr_modify_attrs.EngineWrapper"
}

**Additional Topics:** Vehicle Physics and Movement

### items.descr_modify_attrs.GunWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "shotDispersionRadius"
  ], 
  "bases": [
    "items.descr_modify_attrs.ItemWrapper"
  ]
}

### items.descr_modify_attrs.GunWrapper.shotDispersionRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.descr_modify_attrs.GunWrapper"
}

**Additional Topics:** Aiming and Accuracy

### items.descr_modify_attrs.HP_TO_WATTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

735.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### items.descr_modify_attrs.IS_ARRAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items.descr_modify_attrs.IS_CELLAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine

### items.descr_modify_attrs.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### items.descr_modify_attrs.ItemWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_setters", 
    "isSetter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.descr_modify_attrs.ItemWrapper.isSetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.descr_modify_attrs.ItemWrapper"
}

### items.descr_modify_attrs.KMH_TO_MS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.27778

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### items.descr_modify_attrs.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### items.descr_modify_attrs.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### items.descr_modify_attrs.MODIFIER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ADD", 
    "MUL", 
    "SET"
  ], 
  "bases": []
}

### items.descr_modify_attrs.MS_TO_KMH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3.5999712

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### items.descr_modify_attrs.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items.descr_modify_attrs.TurretWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "rotationSpeedDegrees"
  ], 
  "bases": [
    "items.descr_modify_attrs.ItemWrapper"
  ]
}

**Additional Topics:** Turrets and Guns

### items.descr_modify_attrs.TurretWrapper.rotationSpeedDegrees

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.descr_modify_attrs.TurretWrapper"
}

**Additional Topics:** Turrets and Guns, Vehicle Physics and Movement

### items.descr_modify_attrs.VehDescrWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "_VehDescrWrapper__appendActiveGunFinalizer", 
    "_VehDescrWrapper__hasArmorSpalls", 
    "_VehDescrWrapper__projectileSpeedFactor", 
    "_VehDescrWrapper__xphysics", 
    "ammoBayHealth", 
    "autoShoot", 
    "chassis", 
    "chassisShotDispersionFactors", 
    "dualAccuracy", 
    "dualGun", 
    "engine", 
    "finalize", 
    "fuelTank", 
    "gun", 
    "gunPitchLimits", 
    "gunShotDispersionFactors", 
    "gunShotsLen", 
    "hull", 
    "hullAimingParamsPitch", 
    "projectileSpeedFactor", 
    "radio", 
    "secondaryGun0", 
    "secondaryGunShell0", 
    "secondaryGunShellType0", 
    "secondaryGunShellTypeArmorSpalls0", 
    "secondaryGunShot0", 
    "secondaryGunShots", 
    "secondaryGuns", 
    "shell0", 
    "shell1", 
    "shell2", 
    "shellType0", 
    "shellType1", 
    "shellType2", 
    "shellTypeArmorSpalls0", 
    "shellTypeArmorSpalls1", 
    "shellTypeArmorSpalls2", 
    "shot0", 
    "shot1", 
    "shot2", 
    "shots", 
    "siegeModeParams", 
    "turret", 
    "twinGun", 
    "type", 
    "typeCollisionEffectVelocities", 
    "typeDamageByStaticsChances", 
    "typeInvisibilityDeltas", 
    "xphysicsChassis", 
    "xphysicsEngine"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.descr_modify_attrs.VehDescrWrapper._VehDescrWrapper__appendActiveGunFinalizer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.descr_modify_attrs.VehDescrWrapper"
}

### items.descr_modify_attrs.VehDescrWrapper._VehDescrWrapper__hasArmorSpalls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.descr_modify_attrs.VehDescrWrapper"
}

**Additional Topics:** Armor and Protection

### items.descr_modify_attrs.VehDescrWrapper.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.descr_modify_attrs.VehDescrWrapper"
}

### items.descr_modify_attrs.VehDescrWrapper.projectileSpeedFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.descr_modify_attrs.VehDescrWrapper"
}

**Additional Topics:** Ballistics and Shells, Vehicle Physics and Movement

### items.descr_modify_attrs.XPhysics

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_XPhysics__item", 
    "_XPhysics__xphysics", 
    "chassis", 
    "engine"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Physics and Movement

### items.descr_modify_attrs.XPhysics._XPhysics__item

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemName, itemSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.descr_modify_attrs.XPhysics"
}

**Additional Topics:** Vehicle Physics and Movement

### items.descr_modify_attrs.XPhysics.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.descr_modify_attrs.XPhysics"
}

**Additional Topics:** Vehicle Physics and Movement

### items.descr_modify_attrs.XPhysics.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.descr_modify_attrs.XPhysics"
}

**Additional Topics:** Vehicle Physics and Movement

### items.descr_modify_attrs.applyDescrModifyAttrs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr, modifiersList, filter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.descr_modify_attrs.applyMergedDescrModifyAttrs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr, attrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.descr_modify_attrs.armorSpallProcessor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spallValueName, obj, valueName, index, operation, attrName, value, vehDescrWrapper)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Armor and Protection, Platform and System Integration

### items.descr_modify_attrs.arrayItemApplyerDegrees

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arr, index, value, applier)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.descr_modify_attrs.atan

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

atan(x)

Return the arc tangent (measured in radians) of x.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.descr_modify_attrs.cached_property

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

### items.descr_modify_attrs.cached_property_namedtuple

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

### items.descr_modify_attrs.chassisRotationSpeedDegrees

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chassis, valueName, index, operation, attrName, value, vehDescrWrapper)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### items.descr_modify_attrs.checkAttrName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.descr_modify_attrs.copy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.descr_modify_attrs.degrees

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

degrees(x)

Convert angle x from radians to degrees.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.descr_modify_attrs.enginePowerProcessor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (engine, valueName, index, operation, attrName, value, vehDescrWrapper)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicle Physics and Movement

### items.descr_modify_attrs.getAttrValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr, attrName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.descr_modify_attrs.gunPitchLimitsProcessor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, valueName, index, operation, attrName, value, vehDescrWrapper)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### items.descr_modify_attrs.gunTurretYawLimitsDegrees

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, valueName, index, operation, attrName, value, vehDescrWrapper)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Turrets and Guns

### items.descr_modify_attrs.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.descr_modify_attrs.lrange

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### items.descr_modify_attrs.maxSpeedBackProcesser

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (engine, valueName, index, operation, attrName, value, vehDescrWrapper)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicle Physics and Movement

### items.descr_modify_attrs.maxSpeedForwardProcesser

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (engine, valueName, index, operation, attrName, value, vehDescrWrapper)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicle Physics and Movement

### items.descr_modify_attrs.mergeDescrModifyAttrs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modifiersList, filter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.descr_modify_attrs.parseValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.descr_modify_attrs.partial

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

### items.descr_modify_attrs.processValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, valueName, index, operation, attrName, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### items.descr_modify_attrs.proxy

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

proxy(object[, callback]) -- create a proxy object that weakly
references 'object'.  'callback', if given, is called with a
reference to the proxy when 'object' is about to be finalized.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### items.descr_modify_attrs.radians

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

radians(x)

Convert angle x from degrees to radians.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.descr_modify_attrs.shotSpeedProcessor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, valueName, index, operation, attrName, value, vehDescrWrapper)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicle Physics and Movement

### items.descr_modify_attrs.tan

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

tan(x)

Return the tangent of x (measured in radians).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.descr_modify_attrs.xrange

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

## Relationships

- items.descr_modify_attrs.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.descr_modify_attrs.GunWrapper - **INHERITS** -> items.descr_modify_attrs.ItemWrapper (Runtime class __bases__)
- items.descr_modify_attrs.GunWrapper - **DECLARES_PROPERTY** -> items.descr_modify_attrs.GunWrapper.shotDispersionRadius (Runtime property descriptor)
- items.descr_modify_attrs.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.descr_modify_attrs.cached_property_namedtuple - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.descr_modify_attrs.XPhysics - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.descr_modify_attrs.XPhysics - **DECLARES_PROPERTY** -> items.descr_modify_attrs.XPhysics.engine (Runtime property descriptor)
- items.descr_modify_attrs.XPhysics - **DECLARES_PROPERTY** -> items.descr_modify_attrs.XPhysics.chassis (Runtime property descriptor)
- items.descr_modify_attrs.XPhysics - **DECLARES_METHOD** -> items.descr_modify_attrs.XPhysics._XPhysics__item (Runtime class dictionary)
- items.descr_modify_attrs.VehDescrWrapper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.descr_modify_attrs.VehDescrWrapper - **DECLARES_METHOD** -> items.descr_modify_attrs.VehDescrWrapper.finalize (Runtime class dictionary)
- items.descr_modify_attrs.VehDescrWrapper - **DECLARES_METHOD** -> items.descr_modify_attrs.VehDescrWrapper._VehDescrWrapper__appendActiveGunFinalizer (Runtime class dictionary)
- items.descr_modify_attrs.VehDescrWrapper - **DECLARES_METHOD** -> items.descr_modify_attrs.VehDescrWrapper._VehDescrWrapper__hasArmorSpalls (Runtime class dictionary)
- items.descr_modify_attrs.VehDescrWrapper - **DECLARES_METHOD** -> items.descr_modify_attrs.VehDescrWrapper.projectileSpeedFactor (Runtime class dictionary)
- items.descr_modify_attrs.ItemWrapper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.descr_modify_attrs.ItemWrapper - **DECLARES_METHOD** -> items.descr_modify_attrs.ItemWrapper.isSetter (Runtime class dictionary)
- items.descr_modify_attrs.TurretWrapper - **INHERITS** -> items.descr_modify_attrs.ItemWrapper (Runtime class __bases__)
- items.descr_modify_attrs.TurretWrapper - **DECLARES_PROPERTY** -> items.descr_modify_attrs.TurretWrapper.rotationSpeedDegrees (Runtime property descriptor)
- items.descr_modify_attrs.cached_property - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.descr_modify_attrs - **IMPORTS** -> inspect (Runtime module namespace reference)
- items.descr_modify_attrs.EngineWrapper - **INHERITS** -> items.descr_modify_attrs.ItemWrapper (Runtime class __bases__)
- items.descr_modify_attrs.EngineWrapper - **DECLARES_METHOD** -> items.descr_modify_attrs.EngineWrapper.setSpeedLimits (Runtime class dictionary)
- items.descr_modify_attrs.AttrDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)