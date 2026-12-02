# gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta
- **Objects:** 5
- **Updated:** 2026-12-02 11:03:16

## Objects

### gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareConfiguratorMainMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "VehicleCompareCommonViewMeta", 
    "VehicleCompareConfiguratorMainMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareCommonViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "closeView"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareCommonViewMeta.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareCommonViewMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareConfiguratorMainMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "as_showViewS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleCompareCommonViewMeta.VehicleCompareCommonViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareConfiguratorMainMeta.as_showViewS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareConfiguratorMainMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareConfiguratorMainMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehicleCompareCommonViewMeta.VehicleCompareCommonViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareConfiguratorMainMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareConfiguratorMainMeta.as_showViewS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareCommonViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareCommonViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareCommonViewMeta.closeView (Runtime class dictionary)