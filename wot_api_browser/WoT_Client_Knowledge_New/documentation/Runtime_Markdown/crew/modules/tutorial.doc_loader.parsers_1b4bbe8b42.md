# tutorial.doc_loader.parsers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/tutorial.doc_loader.parsers
- **Objects:** 78
- **Updated:** 2026-12-02 11:23:08

## Objects

### tutorial.doc_loader.parsers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/doc_loader/parsers/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BONUSES_REFS_FILE_PATH", 
    "BonusRefParser", 
    "Chapter", 
    "ChapterParser", 
    "DescriptorData", 
    "DescriptorParser", 
    "HintsData", 
    "HintsParser", 
    "ResMgr", 
    "Scene", 
    "_xml", 
    "absolute_import", 
    "sub_parsers"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.BONUSES_REFS_FILE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/tutorial_docs/bonuses-refs.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### tutorial.doc_loader.parsers.BonusRefParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.BonusRefParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.BonusRefParser"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter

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

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter._Chapter__getEffectsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPostScene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.addGlobalEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effect, isPostScene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.addHasIDEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.addScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.addTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, trigger)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.addVarSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, varSet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.getBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.getBonusID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.getBonusMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.getFilePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### tutorial.doc_loader.parsers.Chapter.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.getGlobalEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPostScene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.getHasIDEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.getInitialScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.getScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.getSharedScenePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### tutorial.doc_loader.parsers.Chapter.getTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, triggerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.getVarSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.hasBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.ignoreBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusCompleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.isBonusReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusCompleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.isInScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scene, nextSceneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.setDefaultSceneID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultSceneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.setFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.setInitialSceneID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initialSceneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Chapter.setValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Chapter"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.ChapterParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_parseEntities", 
    "_parseGlobalRuntimeEffects", 
    "_parseScene", 
    "_parseScenes", 
    "_parseSharedScene", 
    "_parseTriggers", 
    "_parseVars", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.ChapterParser._parseEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section, flags, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.ChapterParser"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.ChapterParser._parseGlobalRuntimeEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section, flags, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.ChapterParser"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.doc_loader.parsers.ChapterParser._parseScene

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.ChapterParser"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.ChapterParser._parseScenes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section, chapter, flags, itemFlags, initial)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.ChapterParser"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.ChapterParser._parseSharedScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter, scene, flags, itemFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.ChapterParser"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.ChapterParser._parseTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section, flags, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.ChapterParser"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.ChapterParser._parseVars

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section, flags, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.ChapterParser"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.ChapterParser.parse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.ChapterParser"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.DescriptorData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "addChapter", 
    "getChapter", 
    "getGuiFilePath", 
    "getInitialChapterID", 
    "getNextChapterID", 
    "isChapterInitial", 
    "setGuiFilePath", 
    "setInitialChapterID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### tutorial.doc_loader.parsers.DescriptorData.addChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorData"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### tutorial.doc_loader.parsers.DescriptorData.getChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorData"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### tutorial.doc_loader.parsers.DescriptorData.getGuiFilePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorData"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Python API and Object Model, XML and Game Configuration

### tutorial.doc_loader.parsers.DescriptorData.getInitialChapterID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorData"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### tutorial.doc_loader.parsers.DescriptorData.getNextChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorData"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### tutorial.doc_loader.parsers.DescriptorData.isChapterInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter, completed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorData"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### tutorial.doc_loader.parsers.DescriptorData.setGuiFilePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorData"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Python API and Object Model, XML and Game Configuration

### tutorial.doc_loader.parsers.DescriptorData.setInitialChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorData"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### tutorial.doc_loader.parsers.DescriptorParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_DescriptorParser__parseChapterSummaries", 
    "_getCommonChapterValues", 
    "_parseBonus", 
    "_parseChapter", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### tutorial.doc_loader.parsers.DescriptorParser._DescriptorParser__parseChapterSummaries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section, descriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorParser"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### tutorial.doc_loader.parsers.DescriptorParser._getCommonChapterValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses, subSection, xmlCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorParser"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### tutorial.doc_loader.parsers.DescriptorParser._parseBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, section, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorParser"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### tutorial.doc_loader.parsers.DescriptorParser._parseChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses, descriptor, subSection, xmlCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorParser"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### tutorial.doc_loader.parsers.DescriptorParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.DescriptorParser"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### tutorial.doc_loader.parsers.HintsData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_delHints", 
    "addHint", 
    "getGuiFilePath", 
    "getHints", 
    "getHintsCount", 
    "hintsForItem", 
    "markAsShown", 
    "markHintsAsShown", 
    "setGuiFilePath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.HintsData._delHints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (hintsList, ids)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.HintsData"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.HintsData.addHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.HintsData"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.HintsData.getGuiFilePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.HintsData"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### tutorial.doc_loader.parsers.HintsData.getHints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.HintsData"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.HintsData.getHintsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.HintsData"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.HintsData.hintsForItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.HintsData"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.HintsData.markAsShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID, hintID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.HintsData"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.HintsData.markHintsAsShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hintIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.HintsData"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.HintsData.setGuiFilePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.HintsData"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### tutorial.doc_loader.parsers.HintsParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.HintsParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (filePath, excludedHints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.HintsParser"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Scene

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

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Scene.addEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Scene"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.doc_loader.parsers.Scene.addGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Scene"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Scene.addPostEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Scene"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.doc_loader.parsers.Scene.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Scene"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Scene.getEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Scene"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### tutorial.doc_loader.parsers.Scene.getGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Scene"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Scene.getGuiItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Scene"
}

**Additional Topics:** Equipment and Consumables

### tutorial.doc_loader.parsers.Scene.getPostEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.doc_loader.parsers.Scene"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

## Relationships

- tutorial.doc_loader.parsers.Chapter - **INHERITS** -> tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.getBonusID (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.addVarSet (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.isValid (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.ignoreBonus (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.isBonusReceived (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.getVarSets (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.getFilePath (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.setFlags (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.setInitialSceneID (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.getTrigger (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.getBonusMessage (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.setDefaultSceneID (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.addTrigger (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.getInitialScene (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.addHasIDEntity (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.clear (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.addGlobalEffect (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.getSharedScenePath (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.isInScene (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.hasBonus (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.addScene (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.getScene (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.setValid (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter._Chapter__getEffectsList (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.getBonus (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.getHasIDEntity (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.getFlags (Runtime class dictionary)
- tutorial.doc_loader.parsers.Chapter - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Chapter.getGlobalEffects (Runtime class dictionary)
- tutorial.doc_loader.parsers - **IMPORTS** -> tutorial.doc_loader.sub_parsers (Runtime module namespace reference)
- tutorial.doc_loader.parsers.DescriptorParser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.parsers.DescriptorParser - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.DescriptorParser.parse (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorParser - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.DescriptorParser._DescriptorParser__parseChapterSummaries (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorParser - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.DescriptorParser._parseChapter (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorParser - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.DescriptorParser._getCommonChapterValues (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorParser - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.DescriptorParser._parseBonus (Runtime class dictionary)
- tutorial.doc_loader.parsers.ChapterParser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.parsers.ChapterParser - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.ChapterParser._parseScenes (Runtime class dictionary)
- tutorial.doc_loader.parsers.ChapterParser - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.ChapterParser._parseSharedScene (Runtime class dictionary)
- tutorial.doc_loader.parsers.ChapterParser - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.ChapterParser._parseGlobalRuntimeEffects (Runtime class dictionary)
- tutorial.doc_loader.parsers.ChapterParser - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.ChapterParser._parseVars (Runtime class dictionary)
- tutorial.doc_loader.parsers.ChapterParser - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.ChapterParser.parse (Runtime class dictionary)
- tutorial.doc_loader.parsers.ChapterParser - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.ChapterParser._parseEntities (Runtime class dictionary)
- tutorial.doc_loader.parsers.ChapterParser - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.ChapterParser._parseScene (Runtime class dictionary)
- tutorial.doc_loader.parsers.ChapterParser - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.ChapterParser._parseTriggers (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.parsers.DescriptorData - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.DescriptorData.getInitialChapterID (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorData - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.DescriptorData.getNextChapterID (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorData - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.DescriptorData.isChapterInitial (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorData - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.DescriptorData.getGuiFilePath (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorData - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.DescriptorData.addChapter (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorData - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.DescriptorData.getChapter (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorData - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.DescriptorData.setGuiFilePath (Runtime class dictionary)
- tutorial.doc_loader.parsers.DescriptorData - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.DescriptorData.setInitialChapterID (Runtime class dictionary)
- tutorial.doc_loader.parsers.Scene - **INHERITS** -> tutorial.data.has_id.HasID (Runtime class __bases__)
- tutorial.doc_loader.parsers.Scene - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Scene.addPostEffect (Runtime class dictionary)
- tutorial.doc_loader.parsers.Scene - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Scene.getPostEffects (Runtime class dictionary)
- tutorial.doc_loader.parsers.Scene - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Scene.clear (Runtime class dictionary)
- tutorial.doc_loader.parsers.Scene - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Scene.addEffect (Runtime class dictionary)
- tutorial.doc_loader.parsers.Scene - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Scene.getGuiItems (Runtime class dictionary)
- tutorial.doc_loader.parsers.Scene - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Scene.getGuiItem (Runtime class dictionary)
- tutorial.doc_loader.parsers.Scene - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Scene.getEffects (Runtime class dictionary)
- tutorial.doc_loader.parsers.Scene - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.Scene.addGuiItem (Runtime class dictionary)
- tutorial.doc_loader.parsers - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- tutorial.doc_loader.parsers.HintsData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.parsers.HintsData - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.HintsData.addHint (Runtime class dictionary)
- tutorial.doc_loader.parsers.HintsData - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.HintsData.markHintsAsShown (Runtime class dictionary)
- tutorial.doc_loader.parsers.HintsData - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.HintsData.getHintsCount (Runtime class dictionary)
- tutorial.doc_loader.parsers.HintsData - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.HintsData.getGuiFilePath (Runtime class dictionary)
- tutorial.doc_loader.parsers.HintsData - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.HintsData._delHints (Runtime class dictionary)
- tutorial.doc_loader.parsers.HintsData - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.HintsData.hintsForItem (Runtime class dictionary)
- tutorial.doc_loader.parsers.HintsData - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.HintsData.getHints (Runtime class dictionary)
- tutorial.doc_loader.parsers.HintsData - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.HintsData.setGuiFilePath (Runtime class dictionary)
- tutorial.doc_loader.parsers.HintsData - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.HintsData.markAsShown (Runtime class dictionary)
- tutorial.doc_loader.parsers - **IMPORTS** -> items._xml (Runtime module namespace reference)
- tutorial.doc_loader.parsers.BonusRefParser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.parsers.BonusRefParser - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.BonusRefParser.parse (Runtime class dictionary)
- tutorial.doc_loader.parsers.HintsParser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.doc_loader.parsers.HintsParser - **DECLARES_METHOD** -> tutorial.doc_loader.parsers.HintsParser.parse (Runtime class dictionary)