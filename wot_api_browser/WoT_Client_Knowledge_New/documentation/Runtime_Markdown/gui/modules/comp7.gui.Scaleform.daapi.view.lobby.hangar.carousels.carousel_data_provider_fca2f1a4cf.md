# comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider
- **Objects:** 5
- **Updated:** 2026-12-02 10:58:00

## Objects

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/hangar/carousels/carousel_data_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BattlePassCarouselDataProvider", 
    "Comp7CarouselDataProvider", 
    "absolute_import"
  ]
}

**Additional Topics:** Hangar and Garage

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.BattlePassCarouselDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_buildVehicle", 
    "_isBattlePassHidden", 
    "battlePassController"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.carousel_data_provider.HangarCarouselDataProvider"
  ]
}

**Additional Topics:** Hangar and Garage

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.BattlePassCarouselDataProvider._buildVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.BattlePassCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.BattlePassCarouselDataProvider._isBattlePassHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.BattlePassCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.Comp7CarouselDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.carousel_data_provider.BattlePassCarouselDataProvider"
  ]
}

**Additional Topics:** Hangar and Garage

## Relationships

- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.Comp7CarouselDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.carousel_data_provider.BattlePassCarouselDataProvider (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.BattlePassCarouselDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.carousel_data_provider.HangarCarouselDataProvider (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.BattlePassCarouselDataProvider - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.BattlePassCarouselDataProvider._isBattlePassHidden (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.BattlePassCarouselDataProvider - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_data_provider.BattlePassCarouselDataProvider._buildVehicle (Runtime class dictionary)