# gui.Scaleform.daapi.view.lobby.store.action_composer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.store.action_composer
- **Objects:** 41
- **Updated:** 2026-12-02 11:02:08

## Objects

### gui.Scaleform.daapi.view.lobby.store.action_composer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/store/action_composer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ActionComposer", 
    "ComposedActionsCollection", 
    "CompositionRule", 
    "DropSkillsActionsCollection", 
    "DropSkillsRule", 
    "EquipmentActionsCollection", 
    "EquipmentRule", 
    "LOG_WARNING", 
    "PremiumActionsCollection", 
    "PremiumRule", 
    "ShellActionsCollection", 
    "ShellsRule", 
    "SimpleMixCollection", 
    "TankmenActionsCollection", 
    "TankmenRule", 
    "absolute_import", 
    "findFirst", 
    "first", 
    "lmap", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ActionComposer__composeCollections", 
    "_ActionComposer__compositionRules", 
    "add", 
    "getActions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer._ActionComposer__composeCollections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer"
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer"
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer"
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "add", 
    "compose"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection"
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection.compose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection"
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_applicableParamsNames", 
    "applicableTo", 
    "canAdd", 
    "getType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule.applicableTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule"
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule.canAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (collection, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule"
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule"
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.DropSkillsActionsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_localizationKey"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.DropSkillsRule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_applicableParamsNames", 
    "collectionClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.DropSkillsRule.collectionClass

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.DropSkillsRule"
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.EquipmentActionsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_localizationKey"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.action_composer.EquipmentRule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_applicableParamsNames", 
    "collectionClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.action_composer.EquipmentRule.collectionClass

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.EquipmentRule"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.action_composer.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.PremiumActionsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_groupMarkers", 
    "_localizationKey", 
    "compose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection"
  ]
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.action_composer.PremiumActionsCollection.compose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.PremiumActionsCollection"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.action_composer.PremiumRule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_applicableParamsNames", 
    "collectionClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule"
  ]
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.action_composer.PremiumRule.collectionClass

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.PremiumRule"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.action_composer.ShellActionsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_localizationKey"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.ShellsRule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_applicableParamsNames", 
    "collectionClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.ShellsRule.collectionClass

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.ShellsRule"
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_buildCompositionName", 
    "_canCompose", 
    "_cmpActions", 
    "_composeActions", 
    "_findBetter", 
    "_groupMarkers", 
    "_localizationKey", 
    "_separateActions", 
    "compose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._buildCompositionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compositionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection"
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._canCompose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action1, action2)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection"
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._cmpActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (action1, action2)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection"
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._composeActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection"
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._findBetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, actionsGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection"
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._separateActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection"
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection.compose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection"
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.TankmenActionsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_localizationKey"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.TankmenRule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_applicableParamsNames", 
    "collectionClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.TankmenRule.collectionClass

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.action_composer.TankmenRule"
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.action_composer.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule.applicableTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule.canAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.ShellActionsCollection - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.PremiumRule - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.PremiumRule - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.PremiumRule.collectionClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection.compose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection.add (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.EquipmentActionsCollection - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.PremiumActionsCollection - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.PremiumActionsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.PremiumActionsCollection.compose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.TankmenRule - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.TankmenRule - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.TankmenRule.collectionClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.action_composer.ComposedActionsCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._canCompose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection.compose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._composeActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._findBetter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._separateActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._buildCompositionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection._cmpActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.TankmenActionsCollection - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.DropSkillsActionsCollection - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.action_composer.SimpleMixCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.EquipmentRule - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.EquipmentRule - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.EquipmentRule.collectionClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.DropSkillsRule - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.DropSkillsRule - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.DropSkillsRule.collectionClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer.add (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer._ActionComposer__composeCollections (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.ActionComposer.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.action_composer.ShellsRule - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.action_composer.CompositionRule (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.action_composer.ShellsRule - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.action_composer.ShellsRule.collectionClass (Runtime class dictionary)