# comp7_light.gui.impl.lobby.missions.missions_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.missions.missions_helpers
- **Objects:** 7
- **Updated:** 2026-12-02 10:58:43

## Objects

### comp7_light.gui.impl.lobby.missions.missions_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/missions/missions_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Comp7LightMissionsGuiHelper", 
    "DefaultMissionsGuiHelper", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.missions.missions_helpers.Comp7LightMissionsGuiHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.missions.missions_helpers.Comp7LightMissionsGuiHelper.isDailyMissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.missions.missions_helpers.Comp7LightMissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.missions.missions_helpers.Comp7LightMissionsGuiHelper.isPM3MissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.missions.missions_helpers.Comp7LightMissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isDailyMissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isPM3MissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

## Relationships

- comp7_light.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper - **INHERITS** -> gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)
- comp7_light.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- comp7_light.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- comp7_light.gui.impl.lobby.missions.missions_helpers.Comp7LightMissionsGuiHelper - **INHERITS** -> gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper (Runtime class __bases__)
- comp7_light.gui.impl.lobby.missions.missions_helpers.Comp7LightMissionsGuiHelper - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.missions.missions_helpers.Comp7LightMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- comp7_light.gui.impl.lobby.missions.missions_helpers.Comp7LightMissionsGuiHelper - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.missions.missions_helpers.Comp7LightMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)