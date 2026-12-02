# comp7_light.gui.prb_control.entities.base.ctx

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.prb_control.entities.base.ctx
- **Objects:** 7
- **Updated:** 2026-12-02 10:58:46

## Objects

### comp7_light.gui.prb_control.entities.base.ctx

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/prb_control/entities/base/ctx.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "Comp7LightPrbAction", 
    "PrbAction", 
    "ReprInjector", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.base.ctx.Comp7LightPrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getSquadSize"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbAction"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.base.ctx.Comp7LightPrbAction.getSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.base.ctx.Comp7LightPrbAction"
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.base.ctx.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.base.ctx.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.base.ctx.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.base.ctx.ReprInjector"
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.entities.base.ctx.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.base.ctx.ReprInjector"
}

**Additional Topics:** User Interface

## Relationships

- comp7_light.gui.prb_control.entities.base.ctx.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.base.ctx.ReprInjector - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.base.ctx.ReprInjector.simple (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.base.ctx.ReprInjector - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.base.ctx.ReprInjector.withParent (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.base.ctx.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.base.ctx.Comp7LightPrbAction - **INHERITS** -> gui.prb_control.entities.base.ctx.PrbAction (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.base.ctx.Comp7LightPrbAction - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.base.ctx.Comp7LightPrbAction.getSquadSize (Runtime class dictionary)