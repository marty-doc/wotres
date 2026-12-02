# gui.Scaleform.daapi.view.lobby.image_view.image_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.image_view.image_view
- **Objects:** 10
- **Updated:** 2026-12-02 11:01:32

## Objects

### gui.Scaleform.daapi.view.lobby.image_view.image_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/image_view/image_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "HANGAR_FILTERED_SOUND_SPACE", 
    "ImageView", 
    "ImageViewMeta", 
    "_IMAGE_ROOT_PATH", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.image_view.image_view.HANGAR_FILTERED_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_populate", 
    "onClose", 
    "setBgPath"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ImageViewMeta.ImageViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView"
}

### gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView.onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView"
}

### gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView.setBgPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView"
}

### gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setBgPathS", 
    "onClose"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageViewMeta.as_setBgPathS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageViewMeta"
}

### gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageViewMeta.onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageViewMeta"
}

### gui.Scaleform.daapi.view.lobby.image_view.image_view._IMAGE_ROOT_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../maps/icons/imageView

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageViewMeta.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageViewMeta.as_setBgPathS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.image_view.image_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView - **INHERITS** -> gui.Scaleform.daapi.view.meta.ImageViewMeta.ImageViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView.setBgPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.image_view.image_view.ImageView.onClose (Runtime class dictionary)