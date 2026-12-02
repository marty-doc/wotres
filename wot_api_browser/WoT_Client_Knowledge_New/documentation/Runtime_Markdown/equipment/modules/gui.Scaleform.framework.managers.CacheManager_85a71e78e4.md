# gui.Scaleform.framework.managers.CacheManager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.Scaleform.framework.managers.CacheManager
- **Objects:** 6
- **Updated:** 2026-12-02 11:03:28

## Objects

### gui.Scaleform.framework.managers.CacheManager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/managers/CacheManager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CacheManager", 
    "CacheManagerMeta", 
    "GUI_SETTINGS", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.managers.CacheManager.CacheManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getSettings"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.CacheManagerMeta.CacheManagerMeta"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.managers.CacheManager.CacheManager.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.CacheManager.CacheManager"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.managers.CacheManager.CacheManagerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getSettings"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.managers.CacheManager.CacheManagerMeta.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.CacheManager.CacheManagerMeta"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.managers.CacheManager.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.Scaleform.framework.managers.CacheManager.CacheManagerMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.framework.managers.CacheManager.CacheManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.CacheManager.CacheManagerMeta.getSettings (Runtime class dictionary)
- gui.Scaleform.framework.managers.CacheManager - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.framework.managers.CacheManager.CacheManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.CacheManagerMeta.CacheManagerMeta (Runtime class __bases__)
- gui.Scaleform.framework.managers.CacheManager.CacheManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.CacheManager.CacheManager.getSettings (Runtime class dictionary)