# destructible_entities

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/destructible_entities
- **Objects:** 60
- **Updated:** 2026-12-02 10:58:50

## Objects

### destructible_entities

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/destructible_entities.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "DESTRUCTIBLE_ENTITY_TYPES", 
    "DestructibleEntitiesCache", 
    "DestructibleEntityState", 
    "DestructibleEntityStateComponent", 
    "DestructibleEntityType", 
    "DestructibleMaterialInfo", 
    "EFFECT_MATERIAL_INDEXES_BY_NAMES", 
    "IS_BASEAPP", 
    "IS_BOT", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "IS_WEB", 
    "LOG_DEBUG_DEV", 
    "OrderedDict", 
    "ResMgr", 
    "_readDestructibleEntitiesEffects", 
    "_readMaterials", 
    "_readPointList", 
    "_readState", 
    "_readStateComponent", 
    "_readType", 
    "_xml", 
    "absolute_import", 
    "determineDestructibleEntityTypeID", 
    "g_destructibleEntitiesCache", 
    "init", 
    "material_kinds", 
    "namedtuple"
  ]
}

### destructible_entities.DESTRUCTIBLE_ENTITY_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "EPIC_HEADQUARTER", 
    "EPIC_HEADQUARTER89", 
    "EPIC_HEADQUARTERS"
  ], 
  "bases": []
}

**Additional Topics:** BigWorld Engine, Entities and Components

### destructible_entities.DestructibleEntitiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addDestructibleEntityType", 
    "getDestroyEffectList", 
    "getDestructibleEntityType", 
    "getMapActivityList"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### destructible_entities.DestructibleEntitiesCache.addDestructibleEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destructibleEntityType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.DestructibleEntitiesCache"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### destructible_entities.DestructibleEntitiesCache.getDestroyEffectList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.DestructibleEntitiesCache"
}

**Additional Topics:** Damage and Destruction, Visual Effects

### destructible_entities.DestructibleEntitiesCache.getDestructibleEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.DestructibleEntitiesCache"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### destructible_entities.DestructibleEntitiesCache.getMapActivityList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.DestructibleEntitiesCache"
}

### destructible_entities.DestructibleEntityState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addComponent", 
    "setClientProperties"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components

### destructible_entities.DestructibleEntityState.addComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, stateComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### destructible_entities.DestructibleEntityState.setClientProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.DestructibleEntityState"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components

### destructible_entities.DestructibleEntityStateComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "setClientProperties"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### destructible_entities.DestructibleEntityStateComponent.setClientProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiNode, visualModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.DestructibleEntityStateComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Client-Server Communication, User Interface

### destructible_entities.DestructibleEntityType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addState", 
    "maxNumStateComponents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components

### destructible_entities.DestructibleEntityType.addState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.DestructibleEntityType"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### destructible_entities.DestructibleEntityType.maxNumStateComponents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleEntityType"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### destructible_entities.DestructibleMaterialInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

DestructibleMaterialInfo(kind, armor, effectMaterialIdx, extra, vehicleDamageFactor, useHitAngle, mayRicochet, collideOnceOnly, checkCaliberForRicochet, checkCaliberForHitAngleNorm)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "armor", 
    "checkCaliberForHitAngleNorm", 
    "checkCaliberForRicochet", 
    "collideOnceOnly", 
    "effectMaterialIdx", 
    "extra", 
    "kind", 
    "mayRicochet", 
    "useHitAngle", 
    "vehicleDamageFactor"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Armor and Protection, Damage and Destruction, Visual Effects, Penetration and Ricochets

### destructible_entities.DestructibleMaterialInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

**Additional Topics:** Graphics and Rendering

### destructible_entities.DestructibleMaterialInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DestructibleMaterialInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

**Additional Topics:** Graphics and Rendering

### destructible_entities.DestructibleMaterialInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DestructibleMaterialInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

**Additional Topics:** Graphics and Rendering

### destructible_entities.DestructibleMaterialInfo.armor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

**Additional Topics:** Armor and Protection, Graphics and Rendering

### destructible_entities.DestructibleMaterialInfo.checkCaliberForHitAngleNorm

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

**Additional Topics:** Graphics and Rendering

### destructible_entities.DestructibleMaterialInfo.checkCaliberForRicochet

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

**Additional Topics:** Penetration and Ricochets, Graphics and Rendering

### destructible_entities.DestructibleMaterialInfo.collideOnceOnly

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

**Additional Topics:** Graphics and Rendering

### destructible_entities.DestructibleMaterialInfo.effectMaterialIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

**Additional Topics:** Visual Effects, Graphics and Rendering

### destructible_entities.DestructibleMaterialInfo.extra

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

**Additional Topics:** Graphics and Rendering

### destructible_entities.DestructibleMaterialInfo.kind

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

**Additional Topics:** Graphics and Rendering

### destructible_entities.DestructibleMaterialInfo.mayRicochet

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

**Additional Topics:** Penetration and Ricochets, Graphics and Rendering

### destructible_entities.DestructibleMaterialInfo.useHitAngle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

**Additional Topics:** Graphics and Rendering

### destructible_entities.DestructibleMaterialInfo.vehicleDamageFactor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "destructible_entities.DestructibleMaterialInfo"
}

**Additional Topics:** Damage and Destruction, Graphics and Rendering, Vehicles

### destructible_entities.IS_BASEAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine

### destructible_entities.IS_BOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### destructible_entities.IS_CELLAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine

### destructible_entities.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### destructible_entities.IS_WEB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### destructible_entities.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### destructible_entities.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### destructible_entities.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "destructible_entities.OrderedDict"
}

### destructible_entities._readDestructibleEntitiesEffects

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filename)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects

### destructible_entities._readMaterials

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parentXmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Graphics and Rendering

### destructible_entities._readPointList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### destructible_entities._readState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### destructible_entities._readStateComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### destructible_entities._readType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### destructible_entities.determineDestructibleEntityTypeID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (validVehicleLevels, defaultTypeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components

### destructible_entities.g_destructibleEntitiesCache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "mapActivityLists", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "destructibleEntityTypes", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "materials", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "destroyEffectLists", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "destructible_entities.DestructibleEntitiesCache"
}

### destructible_entities.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### destructible_entities.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- destructible_entities.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- destructible_entities.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- destructible_entities.OrderedDict - **DECLARES_METHOD** -> destructible_entities.OrderedDict.keys (Runtime class dictionary)
- destructible_entities.OrderedDict - **DECLARES_METHOD** -> destructible_entities.OrderedDict.iteritems (Runtime class dictionary)
- destructible_entities.OrderedDict - **DECLARES_METHOD** -> destructible_entities.OrderedDict.update (Runtime class dictionary)
- destructible_entities.OrderedDict - **DECLARES_METHOD** -> destructible_entities.OrderedDict.pop (Runtime class dictionary)
- destructible_entities.OrderedDict - **DECLARES_METHOD** -> destructible_entities.OrderedDict.move_to_end (Runtime class dictionary)
- destructible_entities.OrderedDict - **DECLARES_METHOD** -> destructible_entities.OrderedDict.popitem (Runtime class dictionary)
- destructible_entities.OrderedDict - **DECLARES_METHOD** -> destructible_entities.OrderedDict.copy (Runtime class dictionary)
- destructible_entities.OrderedDict - **DECLARES_METHOD** -> destructible_entities.OrderedDict.iterkeys (Runtime class dictionary)
- destructible_entities.OrderedDict - **DECLARES_METHOD** -> destructible_entities.OrderedDict.fromkeys (Runtime class dictionary)
- destructible_entities.OrderedDict - **DECLARES_METHOD** -> destructible_entities.OrderedDict.setdefault (Runtime class dictionary)
- destructible_entities.OrderedDict - **DECLARES_METHOD** -> destructible_entities.OrderedDict.items (Runtime class dictionary)
- destructible_entities.OrderedDict - **DECLARES_METHOD** -> destructible_entities.OrderedDict.clear (Runtime class dictionary)
- destructible_entities.OrderedDict - **DECLARES_METHOD** -> destructible_entities.OrderedDict.values (Runtime class dictionary)
- destructible_entities.OrderedDict - **DECLARES_METHOD** -> destructible_entities.OrderedDict.itervalues (Runtime class dictionary)
- destructible_entities.DestructibleEntityState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- destructible_entities.DestructibleEntityState - **DECLARES_METHOD** -> destructible_entities.DestructibleEntityState.setClientProperties (Runtime class dictionary)
- destructible_entities.DestructibleEntityState - **DECLARES_METHOD** -> destructible_entities.DestructibleEntityState.addComponent (Runtime class dictionary)
- destructible_entities - **IMPORTS** -> items._xml (Runtime module namespace reference)
- destructible_entities - **IMPORTS** -> material_kinds (Runtime module namespace reference)
- destructible_entities.DestructibleEntityStateComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- destructible_entities.DestructibleEntityStateComponent - **DECLARES_METHOD** -> destructible_entities.DestructibleEntityStateComponent.setClientProperties (Runtime class dictionary)
- destructible_entities.DestructibleEntityType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- destructible_entities.DestructibleEntityType - **DECLARES_PROPERTY** -> destructible_entities.DestructibleEntityType.maxNumStateComponents (Runtime property descriptor)
- destructible_entities.DestructibleEntityType - **DECLARES_METHOD** -> destructible_entities.DestructibleEntityType.addState (Runtime class dictionary)
- destructible_entities - **EXPOSES_RUNTIME_INSTANCE** -> destructible_entities.DestructibleEntitiesCache (Instance found in module global namespace)
- destructible_entities - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- destructible_entities.DestructibleEntitiesCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- destructible_entities.DestructibleEntitiesCache - **DECLARES_METHOD** -> destructible_entities.DestructibleEntitiesCache.getDestructibleEntityType (Runtime class dictionary)
- destructible_entities.DestructibleEntitiesCache - **DECLARES_METHOD** -> destructible_entities.DestructibleEntitiesCache.addDestructibleEntityType (Runtime class dictionary)
- destructible_entities.DestructibleEntitiesCache - **DECLARES_METHOD** -> destructible_entities.DestructibleEntitiesCache.getDestroyEffectList (Runtime class dictionary)
- destructible_entities.DestructibleEntitiesCache - **DECLARES_METHOD** -> destructible_entities.DestructibleEntitiesCache.getMapActivityList (Runtime class dictionary)
- destructible_entities.DestructibleMaterialInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- destructible_entities.DestructibleMaterialInfo - **DECLARES_PROPERTY** -> destructible_entities.DestructibleMaterialInfo.checkCaliberForRicochet (Runtime property descriptor)
- destructible_entities.DestructibleMaterialInfo - **DECLARES_PROPERTY** -> destructible_entities.DestructibleMaterialInfo.extra (Runtime property descriptor)
- destructible_entities.DestructibleMaterialInfo - **DECLARES_METHOD** -> destructible_entities.DestructibleMaterialInfo._make (Runtime class dictionary)
- destructible_entities.DestructibleMaterialInfo - **DECLARES_METHOD** -> destructible_entities.DestructibleMaterialInfo._replace (Runtime class dictionary)
- destructible_entities.DestructibleMaterialInfo - **DECLARES_PROPERTY** -> destructible_entities.DestructibleMaterialInfo.mayRicochet (Runtime property descriptor)
- destructible_entities.DestructibleMaterialInfo - **DECLARES_METHOD** -> destructible_entities.DestructibleMaterialInfo._asdict (Runtime class dictionary)
- destructible_entities.DestructibleMaterialInfo - **DECLARES_PROPERTY** -> destructible_entities.DestructibleMaterialInfo.kind (Runtime property descriptor)
- destructible_entities.DestructibleMaterialInfo - **DECLARES_PROPERTY** -> destructible_entities.DestructibleMaterialInfo.armor (Runtime property descriptor)
- destructible_entities.DestructibleMaterialInfo - **DECLARES_PROPERTY** -> destructible_entities.DestructibleMaterialInfo.vehicleDamageFactor (Runtime property descriptor)
- destructible_entities.DestructibleMaterialInfo - **DECLARES_PROPERTY** -> destructible_entities.DestructibleMaterialInfo.useHitAngle (Runtime property descriptor)
- destructible_entities.DestructibleMaterialInfo - **DECLARES_PROPERTY** -> destructible_entities.DestructibleMaterialInfo.collideOnceOnly (Runtime property descriptor)
- destructible_entities.DestructibleMaterialInfo - **DECLARES_PROPERTY** -> destructible_entities.DestructibleMaterialInfo.effectMaterialIdx (Runtime property descriptor)
- destructible_entities.DestructibleMaterialInfo - **DECLARES_PROPERTY** -> destructible_entities.DestructibleMaterialInfo.checkCaliberForHitAngleNorm (Runtime property descriptor)