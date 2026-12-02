# helpers.PixieNode

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.PixieNode
- **Objects:** 54
- **Updated:** 2026-12-02 11:18:12

## Objects

### helpers.PixieNode

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/PixieNode.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BaseNodeEffect", 
    "BigWorld", 
    "EffectNode", 
    "EffectsListPlayer", 
    "Math", 
    "NodeEffectList", 
    "PixieBG", 
    "PixieCache", 
    "PixieEffect", 
    "absolute_import", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

**Additional Topics:** XML and Game Configuration

### helpers.PixieNode.BaseNodeEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_enabled", 
    "attach", 
    "detach", 
    "enabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.BaseNodeEffect.attach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.BaseNodeEffect"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.BaseNodeEffect.detach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.BaseNodeEffect"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.BaseNodeEffect.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.PixieNode.BaseNodeEffect"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.EffectNode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "EFFECT_ID", 
    "EFFECT_LIST", 
    "EFFECT_TTL", 
    "_EffectNode__drawOrder", 
    "_EffectNode__effects", 
    "_EffectNode__node", 
    "_EffectNode__nodeDefaultLocalTranslation", 
    "_EffectNode__nodeName", 
    "_EffectNode__remappedNode", 
    "_EffectNode__waterY", 
    "_PIXIE_ENABLED", 
    "_PIXIE_NAME", 
    "_PIXIE_REF", 
    "_PIXIE_TTL", 
    "correctWater", 
    "deactivate", 
    "destroy", 
    "enable", 
    "node", 
    "nodeName", 
    "remapNode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.EffectNode.correctWater

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waterShiftRel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.EffectNode"
}

**Additional Topics:** Visual Effects, Maps and Environment, XML and Game Configuration

### helpers.PixieNode.EffectNode.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.EffectNode"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.EffectNode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.EffectNode"
}

**Additional Topics:** Damage and Destruction, Visual Effects, XML and Game Configuration

### helpers.PixieNode.EffectNode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectID, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.EffectNode"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.EffectNode.node

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.PixieNode.EffectNode"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.EffectNode.nodeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.PixieNode.EffectNode"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.EffectNode.remapNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromNode, toNode, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.EffectNode"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.EffectsListPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_EffectsListPlayer__getKeyPointIdx", 
    "_EffectsListPlayer__isNeedToPlay", 
    "_EffectsListPlayer__playKeyPoint", 
    "activeEffects", 
    "clear", 
    "clearInProgress", 
    "effectsList", 
    "isPlaying", 
    "keyOff", 
    "play", 
    "reattachTo", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.EffectsListPlayer._EffectsListPlayer__isNeedToPlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waitForKeyOff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.EffectsListPlayer._EffectsListPlayer__playKeyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.EffectsListPlayer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.EffectsListPlayer.effectsList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.EffectsListPlayer.isPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.EffectsListPlayer.keyOff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.EffectsListPlayer.play

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.EffectsListPlayer.reattachTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.EffectsListPlayer.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.NodeEffectList

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_NodeEffectList__model", 
    "_NodeEffectList__node", 
    "_NodeEffectList__player", 
    "_NodeEffectList__timeLine", 
    "attach", 
    "deactivate", 
    "detach"
  ], 
  "bases": [
    "helpers.PixieNode.BaseNodeEffect"
  ]
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.NodeEffectList.attach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.NodeEffectList"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.NodeEffectList.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.NodeEffectList"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.NodeEffectList.detach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.NodeEffectList"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.PixieBG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PixieBG__callback", 
    "_PixieBG__data", 
    "_PixieBG__loader", 
    "clear", 
    "destroy", 
    "enablePixie", 
    "force", 
    "name", 
    "onLoad", 
    "onPixieLoaded", 
    "pixie", 
    "scale", 
    "stopEmission", 
    "stopLoading"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** XML and Game Configuration

### helpers.PixieNode.PixieBG.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieBG"
}

**Additional Topics:** XML and Game Configuration

### helpers.PixieNode.PixieBG.destroy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieBG"
}

**Additional Topics:** Damage and Destruction, XML and Game Configuration

### helpers.PixieNode.PixieBG.enablePixie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (pixie, turnOn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieBG"
}

**Additional Topics:** XML and Game Configuration

### helpers.PixieNode.PixieBG.force

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, force)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieBG"
}

**Additional Topics:** XML and Game Configuration

### helpers.PixieNode.PixieBG.onLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (pixieBGRef, newPixie)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieBG"
}

**Additional Topics:** XML and Game Configuration

### helpers.PixieNode.PixieBG.onPixieLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newPixie)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieBG"
}

**Additional Topics:** XML and Game Configuration

### helpers.PixieNode.PixieBG.scale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieBG"
}

**Additional Topics:** XML and Game Configuration

### helpers.PixieNode.PixieBG.stopEmission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieBG"
}

**Additional Topics:** Missions and Objectives, XML and Game Configuration

### helpers.PixieNode.PixieBG.stopLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieBG"
}

**Additional Topics:** XML and Game Configuration

### helpers.PixieNode.PixieCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "decref", 
    "getPixie", 
    "incref", 
    "onPixieLoaded", 
    "pixieCache", 
    "pixiesCount", 
    "refCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** XML and Game Configuration

### helpers.PixieNode.PixieCache.decref

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieCache"
}

**Additional Topics:** XML and Game Configuration

### helpers.PixieNode.PixieCache.getPixie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, callbackData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieCache"
}

**Additional Topics:** XML and Game Configuration

### helpers.PixieNode.PixieCache.incref

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieCache"
}

**Additional Topics:** XML and Game Configuration

### helpers.PixieNode.PixieCache.onPixieLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (pixieBG)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieCache"
}

**Additional Topics:** XML and Game Configuration

### helpers.PixieNode.PixieEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_PixieEffect__attach", 
    "_PixieEffect__attachTTL", 
    "_PixieEffect__detach", 
    "_PixieEffect__detachTTL", 
    "_PixieEffect__effectName", 
    "_PixieEffect__node", 
    "_PixieEffect__pixieRef", 
    "_PixieEffect__ttl", 
    "_PixieEffect__ttlCallback", 
    "attach", 
    "deactivate", 
    "detach", 
    "onLoadedCallback"
  ], 
  "bases": [
    "helpers.PixieNode.BaseNodeEffect"
  ]
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.PixieEffect._PixieEffect__attach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pixie)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieEffect"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.PixieEffect._PixieEffect__attachTTL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pixie)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieEffect"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.PixieEffect._PixieEffect__detach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieEffect"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.PixieEffect._PixieEffect__detachTTL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieEffect"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.PixieEffect.attach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieEffect"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.PixieEffect.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieEffect"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.PixieEffect.detach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieEffect"
}

**Additional Topics:** Visual Effects, XML and Game Configuration

### helpers.PixieNode.PixieEffect.onLoadedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pixie, clone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.PixieNode.PixieEffect"
}

**Additional Topics:** Client-Server Communication, Visual Effects, Events and Handlers, XML and Game Configuration

### helpers.PixieNode.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, XML and Game Configuration

### helpers.PixieNode.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, XML and Game Configuration

## Relationships

- helpers.PixieNode.PixieCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.PixieNode.PixieCache - **DECLARES_METHOD** -> helpers.PixieNode.PixieCache.getPixie (Runtime class dictionary)
- helpers.PixieNode.PixieCache - **DECLARES_METHOD** -> helpers.PixieNode.PixieCache.incref (Runtime class dictionary)
- helpers.PixieNode.PixieCache - **DECLARES_METHOD** -> helpers.PixieNode.PixieCache.decref (Runtime class dictionary)
- helpers.PixieNode.PixieCache - **DECLARES_METHOD** -> helpers.PixieNode.PixieCache.onPixieLoaded (Runtime class dictionary)
- helpers.PixieNode.BaseNodeEffect - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.PixieNode.BaseNodeEffect - **DECLARES_METHOD** -> helpers.PixieNode.BaseNodeEffect.attach (Runtime class dictionary)
- helpers.PixieNode.BaseNodeEffect - **DECLARES_METHOD** -> helpers.PixieNode.BaseNodeEffect.detach (Runtime class dictionary)
- helpers.PixieNode.BaseNodeEffect - **DECLARES_PROPERTY** -> helpers.PixieNode.BaseNodeEffect.enabled (Runtime property descriptor)
- helpers.PixieNode.EffectNode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.PixieNode.EffectNode - **DECLARES_PROPERTY** -> helpers.PixieNode.EffectNode.node (Runtime property descriptor)
- helpers.PixieNode.EffectNode - **DECLARES_METHOD** -> helpers.PixieNode.EffectNode.enable (Runtime class dictionary)
- helpers.PixieNode.EffectNode - **DECLARES_PROPERTY** -> helpers.PixieNode.EffectNode.nodeName (Runtime property descriptor)
- helpers.PixieNode.EffectNode - **DECLARES_METHOD** -> helpers.PixieNode.EffectNode.deactivate (Runtime class dictionary)
- helpers.PixieNode.EffectNode - **DECLARES_METHOD** -> helpers.PixieNode.EffectNode.correctWater (Runtime class dictionary)
- helpers.PixieNode.EffectNode - **DECLARES_METHOD** -> helpers.PixieNode.EffectNode.remapNode (Runtime class dictionary)
- helpers.PixieNode.EffectNode - **DECLARES_METHOD** -> helpers.PixieNode.EffectNode.destroy (Runtime class dictionary)
- helpers.PixieNode - **IMPORTS** -> weakref (Runtime module namespace reference)
- helpers.PixieNode - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- helpers.PixieNode.PixieBG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.PixieNode.PixieBG - **DECLARES_METHOD** -> helpers.PixieNode.PixieBG.onLoad (Runtime class dictionary)
- helpers.PixieNode.PixieBG - **DECLARES_METHOD** -> helpers.PixieNode.PixieBG.scale (Runtime class dictionary)
- helpers.PixieNode.PixieBG - **DECLARES_METHOD** -> helpers.PixieNode.PixieBG.force (Runtime class dictionary)
- helpers.PixieNode.PixieBG - **DECLARES_METHOD** -> helpers.PixieNode.PixieBG.enablePixie (Runtime class dictionary)
- helpers.PixieNode.PixieBG - **DECLARES_METHOD** -> helpers.PixieNode.PixieBG.clear (Runtime class dictionary)
- helpers.PixieNode.PixieBG - **DECLARES_METHOD** -> helpers.PixieNode.PixieBG.onPixieLoaded (Runtime class dictionary)
- helpers.PixieNode.PixieBG - **DECLARES_METHOD** -> helpers.PixieNode.PixieBG.stopEmission (Runtime class dictionary)
- helpers.PixieNode.PixieBG - **DECLARES_METHOD** -> helpers.PixieNode.PixieBG.stopLoading (Runtime class dictionary)
- helpers.PixieNode.PixieBG - **DECLARES_METHOD** -> helpers.PixieNode.PixieBG.destroy (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.PixieNode.EffectsListPlayer - **DECLARES_METHOD** -> helpers.PixieNode.EffectsListPlayer.reattachTo (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer - **DECLARES_METHOD** -> helpers.PixieNode.EffectsListPlayer.play (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer - **DECLARES_METHOD** -> helpers.PixieNode.EffectsListPlayer.clear (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer - **DECLARES_METHOD** -> helpers.PixieNode.EffectsListPlayer.stop (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer - **DECLARES_PROPERTY** -> helpers.PixieNode.EffectsListPlayer.effectsList (Runtime property descriptor)
- helpers.PixieNode.EffectsListPlayer - **DECLARES_METHOD** -> helpers.PixieNode.EffectsListPlayer._EffectsListPlayer__isNeedToPlay (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer - **DECLARES_METHOD** -> helpers.PixieNode.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer - **DECLARES_METHOD** -> helpers.PixieNode.EffectsListPlayer._EffectsListPlayer__playKeyPoint (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer - **DECLARES_METHOD** -> helpers.PixieNode.EffectsListPlayer.keyOff (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer - **DECLARES_PROPERTY** -> helpers.PixieNode.EffectsListPlayer.isPlaying (Runtime property descriptor)
- helpers.PixieNode.NodeEffectList - **INHERITS** -> helpers.PixieNode.BaseNodeEffect (Runtime class __bases__)
- helpers.PixieNode.NodeEffectList - **DECLARES_METHOD** -> helpers.PixieNode.NodeEffectList.attach (Runtime class dictionary)
- helpers.PixieNode.NodeEffectList - **DECLARES_METHOD** -> helpers.PixieNode.NodeEffectList.deactivate (Runtime class dictionary)
- helpers.PixieNode.NodeEffectList - **DECLARES_METHOD** -> helpers.PixieNode.NodeEffectList.detach (Runtime class dictionary)
- helpers.PixieNode - **IMPORTS** -> Math (Runtime module namespace reference)
- helpers.PixieNode.PixieEffect - **INHERITS** -> helpers.PixieNode.BaseNodeEffect (Runtime class __bases__)
- helpers.PixieNode.PixieEffect - **DECLARES_METHOD** -> helpers.PixieNode.PixieEffect._PixieEffect__detachTTL (Runtime class dictionary)
- helpers.PixieNode.PixieEffect - **DECLARES_METHOD** -> helpers.PixieNode.PixieEffect._PixieEffect__attach (Runtime class dictionary)
- helpers.PixieNode.PixieEffect - **DECLARES_METHOD** -> helpers.PixieNode.PixieEffect.attach (Runtime class dictionary)
- helpers.PixieNode.PixieEffect - **DECLARES_METHOD** -> helpers.PixieNode.PixieEffect._PixieEffect__attachTTL (Runtime class dictionary)
- helpers.PixieNode.PixieEffect - **DECLARES_METHOD** -> helpers.PixieNode.PixieEffect.deactivate (Runtime class dictionary)
- helpers.PixieNode.PixieEffect - **DECLARES_METHOD** -> helpers.PixieNode.PixieEffect.detach (Runtime class dictionary)
- helpers.PixieNode.PixieEffect - **DECLARES_METHOD** -> helpers.PixieNode.PixieEffect._PixieEffect__detach (Runtime class dictionary)
- helpers.PixieNode.PixieEffect - **DECLARES_METHOD** -> helpers.PixieNode.PixieEffect.onLoadedCallback (Runtime class dictionary)