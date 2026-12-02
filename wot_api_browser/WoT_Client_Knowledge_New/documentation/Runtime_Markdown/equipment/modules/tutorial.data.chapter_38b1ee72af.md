# tutorial.data.chapter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/tutorial.data.chapter
- **Objects:** 112
- **Updated:** 2026-12-02 11:23:07

## Objects

### tutorial.data.chapter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/data/chapter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "Action", 
    "ActionsHolder", 
    "Bonus", 
    "ChainHint", 
    "Chapter", 
    "Exit", 
    "GameAttribute", 
    "GuiItemCriteria", 
    "GuiItemRef", 
    "GuiItemViewCriteria", 
    "HasID", 
    "HasIDAndTarget", 
    "HasIDConditions", 
    "HasTargetID", 
    "LoadViewData", 
    "Message", 
    "PopUp", 
    "Scene", 
    "SimpleImagePath", 
    "VAR_FINDER_TYPE", 
    "VarSet", 
    "absolute_import", 
    "listvalues", 
    "lmap", 
    "operator"
  ]
}

### tutorial.data.chapter.Action

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "addEffect", 
    "clear", 
    "getEffects"
  ], 
  "bases": [
    "tutorial.data.has_id.HasIDAndTarget"
  ]
}

### tutorial.data.chapter.Action.addEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Action"
}

**Additional Topics:** Visual Effects

### tutorial.data.chapter.Action.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Action"
}

### tutorial.data.chapter.Action.getEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Action"
}

**Additional Topics:** Visual Effects

### tutorial.data.chapter.ActionsHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addAction", 
    "clear", 
    "getAction", 
    "getActionTypes", 
    "getActions", 
    "removeAction", 
    "setActions"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.chapter.ActionsHolder.addAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.ActionsHolder"
}

### tutorial.data.chapter.ActionsHolder.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.ActionsHolder"
}

### tutorial.data.chapter.ActionsHolder.getAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.ActionsHolder"
}

### tutorial.data.chapter.ActionsHolder.getActionTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.ActionsHolder"
}

### tutorial.data.chapter.ActionsHolder.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.ActionsHolder"
}

### tutorial.data.chapter.ActionsHolder.removeAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.ActionsHolder"
}

### tutorial.data.chapter.ActionsHolder.setActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.ActionsHolder"
}

### tutorial.data.chapter.Bonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "getAltBonusValuesConditions", 
    "getAltValues", 
    "getMessage", 
    "getValues"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.chapter.Bonus.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Bonus"
}

### tutorial.data.chapter.Bonus.getAltBonusValuesConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Bonus"
}

### tutorial.data.chapter.Bonus.getAltValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Bonus"
}

### tutorial.data.chapter.Bonus.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Bonus"
}

### tutorial.data.chapter.Bonus.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Bonus"
}

### tutorial.data.chapter.ChainHint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getArrow", 
    "getHideImmediately", 
    "getPadding", 
    "getText", 
    "hasBox"
  ], 
  "bases": [
    "tutorial.data.chapter.ActionsHolder", 
    "tutorial.data.has_id.HasTargetID"
  ]
}

### tutorial.data.chapter.ChainHint.getArrow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.ChainHint"
}

### tutorial.data.chapter.ChainHint.getHideImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.ChainHint"
}

### tutorial.data.chapter.ChainHint.getPadding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.ChainHint"
}

### tutorial.data.chapter.ChainHint.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.ChainHint"
}

**Additional Topics:** Localization and Text

### tutorial.data.chapter.ChainHint.hasBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.ChainHint"
}

### tutorial.data.chapter.Chapter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_Chapter__getEffectsList", 
    "addGlobalEffect", 
    "addHasIDEntity", 
    "addScene", 
    "addTrigger", 
    "addVarSet", 
    "clear", 
    "getBonus", 
    "getBonusID", 
    "getBonusMessage", 
    "getFilePath", 
    "getFlags", 
    "getGlobalEffects", 
    "getHasIDEntity", 
    "getInitialScene", 
    "getScene", 
    "getSharedScenePath", 
    "getTrigger", 
    "getVarSets", 
    "hasBonus", 
    "ignoreBonus", 
    "isBonusReceived", 
    "isInScene", 
    "isValid", 
    "setDefaultSceneID", 
    "setFlags", 
    "setInitialSceneID", 
    "setValid"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.chapter.Chapter._Chapter__getEffectsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPostScene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

**Additional Topics:** Visual Effects

### tutorial.data.chapter.Chapter.addGlobalEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effect, isPostScene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

**Additional Topics:** Visual Effects

### tutorial.data.chapter.Chapter.addHasIDEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### tutorial.data.chapter.Chapter.addScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Chapter.addTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, trigger)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Chapter.addVarSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, varSet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Chapter.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Chapter.getBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Chapter.getBonusID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Chapter.getBonusMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Chapter.getFilePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

**Additional Topics:** File System and Packages

### tutorial.data.chapter.Chapter.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Chapter.getGlobalEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPostScene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

**Additional Topics:** Visual Effects

### tutorial.data.chapter.Chapter.getHasIDEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### tutorial.data.chapter.Chapter.getInitialScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Chapter.getScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Chapter.getSharedScenePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

**Additional Topics:** File System and Packages

### tutorial.data.chapter.Chapter.getTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, triggerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Chapter.getVarSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Chapter.hasBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Chapter.ignoreBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusCompleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Chapter.isBonusReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusCompleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Chapter.isInScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scene, nextSceneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Chapter.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Chapter.setDefaultSceneID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultSceneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Chapter.setFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Chapter.setInitialSceneID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initialSceneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Chapter.setValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Chapter"
}

### tutorial.data.chapter.Exit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getFinishDelay", 
    "getNextChapter", 
    "getNextDelay", 
    "isSpeakOver"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.chapter.Exit.getFinishDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Exit"
}

**Additional Topics:** Timers and Scheduling

### tutorial.data.chapter.Exit.getNextChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Exit"
}

### tutorial.data.chapter.Exit.getNextDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Exit"
}

**Additional Topics:** Timers and Scheduling

### tutorial.data.chapter.Exit.isSpeakOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Exit"
}

### tutorial.data.chapter.GameAttribute

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getArgs", 
    "getName"
  ], 
  "bases": [
    "tutorial.data.has_id.HasIDAndTarget"
  ]
}

**Additional Topics:** XML and Game Configuration

### tutorial.data.chapter.GameAttribute.getArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.GameAttribute"
}

**Additional Topics:** XML and Game Configuration

### tutorial.data.chapter.GameAttribute.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.GameAttribute"
}

**Additional Topics:** XML and Game Configuration

### tutorial.data.chapter.GuiItemCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "tutorial.data.has_id.HasIDAndTarget"
  ]
}

### tutorial.data.chapter.GuiItemCriteria.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.GuiItemCriteria"
}

### tutorial.data.chapter.GuiItemRef

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addNotOnSceneEffect", 
    "addOnSceneEffect", 
    "clear", 
    "getConditions", 
    "getNotOnSceneEffects", 
    "getOnSceneEffects"
  ], 
  "bases": [
    "tutorial.data.has_id.HasTargetID"
  ]
}

### tutorial.data.chapter.GuiItemRef.addNotOnSceneEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.GuiItemRef"
}

**Additional Topics:** Visual Effects

### tutorial.data.chapter.GuiItemRef.addOnSceneEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.GuiItemRef"
}

**Additional Topics:** Visual Effects

### tutorial.data.chapter.GuiItemRef.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.GuiItemRef"
}

### tutorial.data.chapter.GuiItemRef.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.GuiItemRef"
}

### tutorial.data.chapter.GuiItemRef.getNotOnSceneEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.GuiItemRef"
}

**Additional Topics:** Visual Effects

### tutorial.data.chapter.GuiItemRef.getOnSceneEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.GuiItemRef"
}

**Additional Topics:** Visual Effects

### tutorial.data.chapter.GuiItemViewCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getComponentIDs", 
    "getValue"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

**Additional Topics:** User Interface

### tutorial.data.chapter.GuiItemViewCriteria.getComponentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.GuiItemViewCriteria"
}

**Additional Topics:** User Interface, Entities and Components

### tutorial.data.chapter.GuiItemViewCriteria.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.GuiItemViewCriteria"
}

**Additional Topics:** User Interface

### tutorial.data.chapter.HasID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getID", 
    "getType", 
    "setID"
  ], 
  "bases": [
    "tutorial.data.has_id.IHasID"
  ]
}

### tutorial.data.chapter.HasID.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.HasID"
}

### tutorial.data.chapter.HasID.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.HasID"
}

### tutorial.data.chapter.HasID.setID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.HasID"
}

### tutorial.data.chapter.HasIDAndTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.has_id.HasID", 
    "tutorial.data.has_id.HasTargetID"
  ]
}

### tutorial.data.chapter.HasIDConditions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "appendEitherBlock", 
    "clear", 
    "eitherBlocks"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.chapter.HasIDConditions.appendEitherBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, block)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.HasIDConditions"
}

### tutorial.data.chapter.HasIDConditions.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.HasIDConditions"
}

### tutorial.data.chapter.HasIDConditions.eitherBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.HasIDConditions"
}

### tutorial.data.chapter.HasTargetID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getTargetID", 
    "setTargetID"
  ], 
  "bases": [
    "tutorial.data.has_id.IHasTargetID"
  ]
}

### tutorial.data.chapter.HasTargetID.getTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.HasTargetID"
}

### tutorial.data.chapter.HasTargetID.setTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.HasTargetID"
}

### tutorial.data.chapter.LoadViewData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getAlias", 
    "getCtx", 
    "getScope"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

**Additional Topics:** User Interface

### tutorial.data.chapter.LoadViewData.getAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.LoadViewData"
}

**Additional Topics:** User Interface

### tutorial.data.chapter.LoadViewData.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.LoadViewData"
}

**Additional Topics:** User Interface

### tutorial.data.chapter.LoadViewData.getScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.LoadViewData"
}

**Additional Topics:** User Interface

### tutorial.data.chapter.Message

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getGuiType", 
    "getText"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.chapter.Message.getGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Message"
}

### tutorial.data.chapter.Message.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Message"
}

**Additional Topics:** Localization and Text

### tutorial.data.chapter.PopUp

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getContent", 
    "getVarRef", 
    "isContentFull"
  ], 
  "bases": [
    "tutorial.data.chapter.ActionsHolder"
  ]
}

### tutorial.data.chapter.PopUp.getContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.PopUp"
}

### tutorial.data.chapter.PopUp.getVarRef

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.PopUp"
}

### tutorial.data.chapter.PopUp.isContentFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.PopUp"
}

### tutorial.data.chapter.Scene

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "addEffect", 
    "addGuiItem", 
    "addPostEffect", 
    "clear", 
    "getEffects", 
    "getGuiItem", 
    "getGuiItems", 
    "getPostEffects"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.chapter.Scene.addEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Scene"
}

**Additional Topics:** Visual Effects

### tutorial.data.chapter.Scene.addGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Scene"
}

### tutorial.data.chapter.Scene.addPostEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Scene"
}

**Additional Topics:** Visual Effects

### tutorial.data.chapter.Scene.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Scene"
}

### tutorial.data.chapter.Scene.getEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Scene"
}

**Additional Topics:** Visual Effects

### tutorial.data.chapter.Scene.getGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Scene"
}

### tutorial.data.chapter.Scene.getGuiItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Scene"
}

### tutorial.data.chapter.Scene.getPostEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.Scene"
}

**Additional Topics:** Visual Effects

### tutorial.data.chapter.SimpleImagePath

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getImagePaths"
  ], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

**Additional Topics:** File System and Packages

### tutorial.data.chapter.SimpleImagePath.getImagePaths

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, varSummary)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.chapter.SimpleImagePath"
}

**Additional Topics:** File System and Packages

### tutorial.data.chapter.VAR_FINDER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "GAME_ATTRIBUTE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.chapter.VarSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.has_id.HasID"
  ]
}

### tutorial.data.chapter.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tutorial.data.chapter.lmap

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

**Additional Topics:** Client-Server Communication, Maps and Environment

## Relationships

- tutorial.data.chapter.Chapter - **INHERITS** -> tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.getBonusID (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.addVarSet (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.isValid (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.ignoreBonus (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.isBonusReceived (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.getVarSets (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.getFilePath (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.setFlags (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.setInitialSceneID (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.getTrigger (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.getBonusMessage (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.setDefaultSceneID (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.addTrigger (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.getInitialScene (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.addHasIDEntity (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.clear (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.addGlobalEffect (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.getSharedScenePath (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.isInScene (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.hasBonus (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.addScene (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.getScene (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.setValid (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter._Chapter__getEffectsList (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.getBonus (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.getHasIDEntity (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.getFlags (Runtime class dictionary)
- tutorial.data.chapter.Chapter - **DECLARES_METHOD** -> tutorial.data.chapter.Chapter.getGlobalEffects (Runtime class dictionary)
- tutorial.data.chapter.HasID - **INHERITS** -> tutorial.data.has_id.IHasID (Runtime class __bases__)
- tutorial.data.chapter.HasID - **DECLARES_METHOD** -> tutorial.data.chapter.HasID.setID (Runtime class dictionary)
- tutorial.data.chapter.HasID - **DECLARES_METHOD** -> tutorial.data.chapter.HasID.getType (Runtime class dictionary)
- tutorial.data.chapter.HasID - **DECLARES_METHOD** -> tutorial.data.chapter.HasID.getID (Runtime class dictionary)
- tutorial.data.chapter.HasIDAndTarget - **INHERITS** -> tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.HasIDAndTarget - **INHERITS** -> tutorial.data.has_id.HasTargetID (Runtime class __bases__)
- tutorial.data.chapter.SimpleImagePath - **INHERITS** -> tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.SimpleImagePath - **DECLARES_METHOD** -> tutorial.data.chapter.SimpleImagePath.getImagePaths (Runtime class dictionary)
- tutorial.data.chapter.LoadViewData - **INHERITS** -> tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.LoadViewData - **DECLARES_METHOD** -> tutorial.data.chapter.LoadViewData.getAlias (Runtime class dictionary)
- tutorial.data.chapter.LoadViewData - **DECLARES_METHOD** -> tutorial.data.chapter.LoadViewData.getScope (Runtime class dictionary)
- tutorial.data.chapter.LoadViewData - **DECLARES_METHOD** -> tutorial.data.chapter.LoadViewData.getCtx (Runtime class dictionary)
- tutorial.data.chapter.ChainHint - **INHERITS** -> tutorial.data.chapter.ActionsHolder (Runtime class __bases__)
- tutorial.data.chapter.ChainHint - **INHERITS** -> tutorial.data.has_id.HasTargetID (Runtime class __bases__)
- tutorial.data.chapter.ChainHint - **DECLARES_METHOD** -> tutorial.data.chapter.ChainHint.getHideImmediately (Runtime class dictionary)
- tutorial.data.chapter.ChainHint - **DECLARES_METHOD** -> tutorial.data.chapter.ChainHint.getText (Runtime class dictionary)
- tutorial.data.chapter.ChainHint - **DECLARES_METHOD** -> tutorial.data.chapter.ChainHint.getArrow (Runtime class dictionary)
- tutorial.data.chapter.ChainHint - **DECLARES_METHOD** -> tutorial.data.chapter.ChainHint.getPadding (Runtime class dictionary)
- tutorial.data.chapter.ChainHint - **DECLARES_METHOD** -> tutorial.data.chapter.ChainHint.hasBox (Runtime class dictionary)
- tutorial.data.chapter.GuiItemRef - **INHERITS** -> tutorial.data.has_id.HasTargetID (Runtime class __bases__)
- tutorial.data.chapter.GuiItemRef - **DECLARES_METHOD** -> tutorial.data.chapter.GuiItemRef.clear (Runtime class dictionary)
- tutorial.data.chapter.GuiItemRef - **DECLARES_METHOD** -> tutorial.data.chapter.GuiItemRef.addOnSceneEffect (Runtime class dictionary)
- tutorial.data.chapter.GuiItemRef - **DECLARES_METHOD** -> tutorial.data.chapter.GuiItemRef.getOnSceneEffects (Runtime class dictionary)
- tutorial.data.chapter.GuiItemRef - **DECLARES_METHOD** -> tutorial.data.chapter.GuiItemRef.getNotOnSceneEffects (Runtime class dictionary)
- tutorial.data.chapter.GuiItemRef - **DECLARES_METHOD** -> tutorial.data.chapter.GuiItemRef.getConditions (Runtime class dictionary)
- tutorial.data.chapter.GuiItemRef - **DECLARES_METHOD** -> tutorial.data.chapter.GuiItemRef.addNotOnSceneEffect (Runtime class dictionary)
- tutorial.data.chapter.HasIDConditions - **INHERITS** -> tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.HasIDConditions - **DECLARES_METHOD** -> tutorial.data.chapter.HasIDConditions.eitherBlocks (Runtime class dictionary)
- tutorial.data.chapter.HasIDConditions - **DECLARES_METHOD** -> tutorial.data.chapter.HasIDConditions.clear (Runtime class dictionary)
- tutorial.data.chapter.HasIDConditions - **DECLARES_METHOD** -> tutorial.data.chapter.HasIDConditions.appendEitherBlock (Runtime class dictionary)
- tutorial.data.chapter.PopUp - **INHERITS** -> tutorial.data.chapter.ActionsHolder (Runtime class __bases__)
- tutorial.data.chapter.PopUp - **DECLARES_METHOD** -> tutorial.data.chapter.PopUp.isContentFull (Runtime class dictionary)
- tutorial.data.chapter.PopUp - **DECLARES_METHOD** -> tutorial.data.chapter.PopUp.getVarRef (Runtime class dictionary)
- tutorial.data.chapter.PopUp - **DECLARES_METHOD** -> tutorial.data.chapter.PopUp.getContent (Runtime class dictionary)
- tutorial.data.chapter.Exit - **INHERITS** -> tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.Exit - **DECLARES_METHOD** -> tutorial.data.chapter.Exit.getFinishDelay (Runtime class dictionary)
- tutorial.data.chapter.Exit - **DECLARES_METHOD** -> tutorial.data.chapter.Exit.getNextDelay (Runtime class dictionary)
- tutorial.data.chapter.Exit - **DECLARES_METHOD** -> tutorial.data.chapter.Exit.getNextChapter (Runtime class dictionary)
- tutorial.data.chapter.Exit - **DECLARES_METHOD** -> tutorial.data.chapter.Exit.isSpeakOver (Runtime class dictionary)
- tutorial.data.chapter.VAR_FINDER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.data.chapter.Action - **INHERITS** -> tutorial.data.has_id.HasIDAndTarget (Runtime class __bases__)
- tutorial.data.chapter.Action - **DECLARES_METHOD** -> tutorial.data.chapter.Action.clear (Runtime class dictionary)
- tutorial.data.chapter.Action - **DECLARES_METHOD** -> tutorial.data.chapter.Action.addEffect (Runtime class dictionary)
- tutorial.data.chapter.Action - **DECLARES_METHOD** -> tutorial.data.chapter.Action.getEffects (Runtime class dictionary)
- tutorial.data.chapter.ActionsHolder - **INHERITS** -> tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.ActionsHolder - **DECLARES_METHOD** -> tutorial.data.chapter.ActionsHolder.addAction (Runtime class dictionary)
- tutorial.data.chapter.ActionsHolder - **DECLARES_METHOD** -> tutorial.data.chapter.ActionsHolder.getAction (Runtime class dictionary)
- tutorial.data.chapter.ActionsHolder - **DECLARES_METHOD** -> tutorial.data.chapter.ActionsHolder.getActions (Runtime class dictionary)
- tutorial.data.chapter.ActionsHolder - **DECLARES_METHOD** -> tutorial.data.chapter.ActionsHolder.clear (Runtime class dictionary)
- tutorial.data.chapter.ActionsHolder - **DECLARES_METHOD** -> tutorial.data.chapter.ActionsHolder.getActionTypes (Runtime class dictionary)
- tutorial.data.chapter.ActionsHolder - **DECLARES_METHOD** -> tutorial.data.chapter.ActionsHolder.removeAction (Runtime class dictionary)
- tutorial.data.chapter.ActionsHolder - **DECLARES_METHOD** -> tutorial.data.chapter.ActionsHolder.setActions (Runtime class dictionary)
- tutorial.data.chapter.VarSet - **INHERITS** -> tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.HasTargetID - **INHERITS** -> tutorial.data.has_id.IHasTargetID (Runtime class __bases__)
- tutorial.data.chapter.HasTargetID - **DECLARES_METHOD** -> tutorial.data.chapter.HasTargetID.getTargetID (Runtime class dictionary)
- tutorial.data.chapter.HasTargetID - **DECLARES_METHOD** -> tutorial.data.chapter.HasTargetID.setTargetID (Runtime class dictionary)
- tutorial.data.chapter.Bonus - **INHERITS** -> tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.Bonus - **DECLARES_METHOD** -> tutorial.data.chapter.Bonus.getMessage (Runtime class dictionary)
- tutorial.data.chapter.Bonus - **DECLARES_METHOD** -> tutorial.data.chapter.Bonus.getAltBonusValuesConditions (Runtime class dictionary)
- tutorial.data.chapter.Bonus - **DECLARES_METHOD** -> tutorial.data.chapter.Bonus.clear (Runtime class dictionary)
- tutorial.data.chapter.Bonus - **DECLARES_METHOD** -> tutorial.data.chapter.Bonus.getAltValues (Runtime class dictionary)
- tutorial.data.chapter.Bonus - **DECLARES_METHOD** -> tutorial.data.chapter.Bonus.getValues (Runtime class dictionary)
- tutorial.data.chapter.GuiItemViewCriteria - **INHERITS** -> tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.GuiItemViewCriteria - **DECLARES_METHOD** -> tutorial.data.chapter.GuiItemViewCriteria.getComponentIDs (Runtime class dictionary)
- tutorial.data.chapter.GuiItemViewCriteria - **DECLARES_METHOD** -> tutorial.data.chapter.GuiItemViewCriteria.getValue (Runtime class dictionary)
- tutorial.data.chapter.Scene - **INHERITS** -> tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.Scene - **DECLARES_METHOD** -> tutorial.data.chapter.Scene.addPostEffect (Runtime class dictionary)
- tutorial.data.chapter.Scene - **DECLARES_METHOD** -> tutorial.data.chapter.Scene.getPostEffects (Runtime class dictionary)
- tutorial.data.chapter.Scene - **DECLARES_METHOD** -> tutorial.data.chapter.Scene.clear (Runtime class dictionary)
- tutorial.data.chapter.Scene - **DECLARES_METHOD** -> tutorial.data.chapter.Scene.addEffect (Runtime class dictionary)
- tutorial.data.chapter.Scene - **DECLARES_METHOD** -> tutorial.data.chapter.Scene.getGuiItems (Runtime class dictionary)
- tutorial.data.chapter.Scene - **DECLARES_METHOD** -> tutorial.data.chapter.Scene.getGuiItem (Runtime class dictionary)
- tutorial.data.chapter.Scene - **DECLARES_METHOD** -> tutorial.data.chapter.Scene.getEffects (Runtime class dictionary)
- tutorial.data.chapter.Scene - **DECLARES_METHOD** -> tutorial.data.chapter.Scene.addGuiItem (Runtime class dictionary)
- tutorial.data.chapter - **IMPORTS** -> operator (Runtime module namespace reference)
- tutorial.data.chapter.GameAttribute - **INHERITS** -> tutorial.data.has_id.HasIDAndTarget (Runtime class __bases__)
- tutorial.data.chapter.GameAttribute - **DECLARES_METHOD** -> tutorial.data.chapter.GameAttribute.getName (Runtime class dictionary)
- tutorial.data.chapter.GameAttribute - **DECLARES_METHOD** -> tutorial.data.chapter.GameAttribute.getArgs (Runtime class dictionary)
- tutorial.data.chapter.Message - **INHERITS** -> tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.data.chapter.Message - **DECLARES_METHOD** -> tutorial.data.chapter.Message.getText (Runtime class dictionary)
- tutorial.data.chapter.Message - **DECLARES_METHOD** -> tutorial.data.chapter.Message.getGuiType (Runtime class dictionary)
- tutorial.data.chapter.GuiItemCriteria - **INHERITS** -> tutorial.data.has_id.HasIDAndTarget (Runtime class __bases__)
- tutorial.data.chapter.GuiItemCriteria - **DECLARES_METHOD** -> tutorial.data.chapter.GuiItemCriteria.getValue (Runtime class dictionary)