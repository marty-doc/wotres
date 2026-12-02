# gui.Scaleform.framework.managers.ImageManager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.Scaleform.framework.managers.ImageManager
- **Objects:** 11
- **Updated:** 2026-12-02 11:03:28

## Objects

### gui.Scaleform.framework.managers.ImageManager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/managers/ImageManager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "GUI_SETTINGS", 
    "ImageManager", 
    "ImageManagerMeta", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.managers.ImageManager.GUI_SETTINGS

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

### gui.Scaleform.framework.managers.ImageManager.ImageManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_dispose", 
    "_populate", 
    "loadImages", 
    "unloadImages"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.ImageManagerMeta.ImageManagerMeta"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.managers.ImageManager.ImageManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.ImageManager.ImageManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.managers.ImageManager.ImageManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.ImageManager.ImageManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.managers.ImageManager.ImageManager.loadImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sourceData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.ImageManager.ImageManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.managers.ImageManager.ImageManager.unloadImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sourceData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.ImageManager.ImageManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_loadImagesS", 
    "as_setImageCacheSettingsS", 
    "as_unloadImagesS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta.as_loadImagesS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sourceData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta.as_setImageCacheSettingsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxSize, minSize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta.as_unloadImagesS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sourceData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta"
}

**Additional Topics:** User Interface

## Relationships

- gui.Scaleform.framework.managers.ImageManager.ImageManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.ImageManagerMeta.ImageManagerMeta (Runtime class __bases__)
- gui.Scaleform.framework.managers.ImageManager.ImageManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.ImageManager.ImageManager.loadImages (Runtime class dictionary)
- gui.Scaleform.framework.managers.ImageManager.ImageManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.ImageManager.ImageManager._populate (Runtime class dictionary)
- gui.Scaleform.framework.managers.ImageManager.ImageManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.ImageManager.ImageManager.unloadImages (Runtime class dictionary)
- gui.Scaleform.framework.managers.ImageManager.ImageManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.ImageManager.ImageManager._dispose (Runtime class dictionary)
- gui.Scaleform.framework.managers.ImageManager - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta.as_setImageCacheSettingsS (Runtime class dictionary)
- gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta.as_unloadImagesS (Runtime class dictionary)
- gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.ImageManager.ImageManagerMeta.as_loadImagesS (Runtime class dictionary)