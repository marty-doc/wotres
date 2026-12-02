# gui.shared.image_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.image_helper
- **Objects:** 21
- **Updated:** 2026-12-02 11:17:00

## Objects

### gui.shared.image_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/image_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BigWorld", 
    "GF_RES_PROTOCOL", 
    "ImageHelper", 
    "ImagesFetchCoordinator", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "ResMgr", 
    "absolute_import", 
    "adisp_async", 
    "getImageSize", 
    "getTextureLinkByID", 
    "mapTextureToTheMemory", 
    "readLocalImage", 
    "removeTextureFromMemory", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface

### gui.shared.image_helper.GF_RES_PROTOCOL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CACHED_IMG", 
    "CAMO", 
    "IMG", 
    "PNUM", 
    "SWF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.image_helper.ImageHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getMemoryTexturePath", 
    "removeTextureFromMemory", 
    "requestImageByUrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.image_helper.ImageHelper.getMemoryTexturePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.image_helper.ImageHelper"
}

**Additional Topics:** File System and Packages, User Interface, Localization and Text, Graphics and Rendering

### gui.shared.image_helper.ImageHelper.removeTextureFromMemory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (textureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.image_helper.ImageHelper"
}

**Additional Topics:** User Interface, Localization and Text, Graphics and Rendering

### gui.shared.image_helper.ImageHelper.requestImageByUrl

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.image_helper.ImageHelper"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.image_helper.ImagesFetchCoordinator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clearAllMappedImages", 
    "clearMappedImageByUrl", 
    "fetchImageByUrl", 
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.image_helper.ImagesFetchCoordinator.clearAllMappedImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.image_helper.ImagesFetchCoordinator"
}

**Additional Topics:** User Interface

### gui.shared.image_helper.ImagesFetchCoordinator.clearMappedImageByUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.image_helper.ImagesFetchCoordinator"
}

**Additional Topics:** User Interface

### gui.shared.image_helper.ImagesFetchCoordinator.fetchImageByUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.image_helper.ImagesFetchCoordinator"
}

**Additional Topics:** User Interface

### gui.shared.image_helper.ImagesFetchCoordinator.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.image_helper.ImagesFetchCoordinator"
}

**Additional Topics:** User Interface

### gui.shared.image_helper.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.image_helper.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.image_helper.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.image_helper.getImageSize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (imageData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.image_helper.getTextureLinkByID

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Graphics and Rendering

### gui.shared.image_helper.mapTextureToTheMemory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Graphics and Rendering

### gui.shared.image_helper.readLocalImage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.image_helper.removeTextureFromMemory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (textureID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Graphics and Rendering

### gui.shared.image_helper.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.image_helper.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.image_helper.ImageHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.image_helper.ImageHelper - **DECLARES_METHOD** -> gui.shared.image_helper.ImageHelper.getMemoryTexturePath (Runtime class dictionary)
- gui.shared.image_helper.ImageHelper - **DECLARES_METHOD** -> gui.shared.image_helper.ImageHelper.requestImageByUrl (Runtime class dictionary)
- gui.shared.image_helper.ImageHelper - **DECLARES_METHOD** -> gui.shared.image_helper.ImageHelper.removeTextureFromMemory (Runtime class dictionary)
- gui.shared.image_helper - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.shared.image_helper.ImagesFetchCoordinator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.image_helper.ImagesFetchCoordinator - **DECLARES_METHOD** -> gui.shared.image_helper.ImagesFetchCoordinator.fetchImageByUrl (Runtime class dictionary)
- gui.shared.image_helper.ImagesFetchCoordinator - **DECLARES_METHOD** -> gui.shared.image_helper.ImagesFetchCoordinator.fini (Runtime class dictionary)
- gui.shared.image_helper.ImagesFetchCoordinator - **DECLARES_METHOD** -> gui.shared.image_helper.ImagesFetchCoordinator.clearMappedImageByUrl (Runtime class dictionary)
- gui.shared.image_helper.ImagesFetchCoordinator - **DECLARES_METHOD** -> gui.shared.image_helper.ImagesFetchCoordinator.clearAllMappedImages (Runtime class dictionary)
- gui.shared.image_helper.GF_RES_PROTOCOL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.image_helper - **IMPORTS** -> BigWorld (Runtime module namespace reference)