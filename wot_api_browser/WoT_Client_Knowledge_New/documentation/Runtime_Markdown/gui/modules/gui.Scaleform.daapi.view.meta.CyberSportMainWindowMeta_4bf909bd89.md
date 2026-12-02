# gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta
- **Objects:** 4
- **Updated:** 2026-12-02 11:02:50

## Objects

### gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/CyberSportMainWindowMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CyberSportMainWindowMeta", 
    "RallyMainWindowWithSearch"
  ]
}

### gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta.CyberSportMainWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "showHelp"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.RallyMainWindowWithSearch.RallyMainWindowWithSearch"
  ]
}

### gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta.CyberSportMainWindowMeta.showHelp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, helpId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta.CyberSportMainWindowMeta"
}

### gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta.RallyMainWindowWithSearch

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RallyMainWindowWithSearchMeta.RallyMainWindowWithSearchMeta"
  ]
}

## Relationships

- gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta.CyberSportMainWindowMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.rally.RallyMainWindowWithSearch.RallyMainWindowWithSearch (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta.CyberSportMainWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta.CyberSportMainWindowMeta.showHelp (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CyberSportMainWindowMeta.RallyMainWindowWithSearch - **INHERITS** -> gui.Scaleform.daapi.view.meta.RallyMainWindowWithSearchMeta.RallyMainWindowWithSearchMeta (Runtime class __bases__)