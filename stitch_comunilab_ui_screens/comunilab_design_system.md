---
name: "ComuniLab — Oscuro Cálido"
description: "Identidad editorial en modo oscuro cálido para diseño y auditoría de intervenciones comunitarias: fondo (#121413), superficies (#1A1D1B, #222623), bordes (#2E3430), texto (#F2EFE9, #A3ABA5), acento terracota (#D97742 sobre #141210), estados de auditoría (#34D399, #FBBF24, #F87171), con Onest en todo el sistema."
---

## Overview

ComuniLab es una herramienta profesional de diseño, planificación y auditoría de intervenciones comunitarias basadas en evidencia, con superficies planas en modo oscuro cálido, bordes finos de 1px y tipografía Onest en todo el sistema.

## Colors

- **Fondo y superficies**: `#121413` (`warm-canvas` / `field-canvas`), `#1A1D1B` (`surface`) con bordes finos de `1px` en `#2E3430` (`outline` / `outline-variant`), y `#222623` (`surface-container`) para superficies secundarias y acordeones.
- **Texto**: `#F2EFE9` (`on-surface`) y `#A3ABA5` (`on-surface-variant`).
- **Acento principal amarillo cálido**: `#FBBF24` (`primary` / `terracotta`) con texto `#141210` (`on-primary`).
- **Estados discretos de auditoría**: Aprobado (`#34D399` sobre `#132A20`), Observaciones (`#FBBF24` sobre `#2C2211`) y Alerta (`#F87171` sobre `#2D1515`).

```yaml
colors:
  terracotta: "#FBBF24"
  primary: "#FBBF24"
  on-primary: "#141210"
  primary-hover: "#FCD34D"
  primary-container: "#2C2211"
  on-primary-container: "#FDE68A"
  warm-canvas: "#121413"
  field-canvas: "#121413"
  surface: "#1A1D1B"
  on-surface: "#F2EFE9"
  on-surface-variant: "#A3ABA5"
  surface-container-low: "#1E221F"
  surface-container: "#222623"
  surface-container-high: "#2A2F2B"
  outline: "#2E3430"
  outline-variant: "#2E3430"
  olive: "#34D399"
  success: "#34D399"
  on-success: "#132A20"
  success-container: "#132A20"
  on-success-container: "#34D399"
  amber: "#FBBF24"
  warning: "#FBBF24"
  on-warning: "#2C2211"
  warning-container: "#2C2211"
  on-warning-container: "#FBBF24"
  neutral-badge: "#222623"
  on-neutral-badge: "#A3ABA5"
  muted-red: "#F87171"
  error: "#F87171"
  on-error: "#2D1515"
  error-container: "#2D1515"
  on-error-container: "#F87171"
```

## Typography

**Onest** se utiliza en todo el sistema para títulos, marca, cuerpo, formularios y datos tabulares.

Icons: Inline SVG

```yaml
typography:
  display-xl:
    fontFamily: "Onest"
    fontSize: 48px
    fontWeight: 700
    lineHeight: 52px
    letterSpacing: -1px
  display-lg:
    fontFamily: "Onest"
    fontSize: 34px
    fontWeight: 600
    lineHeight: 40px
    letterSpacing: -0.5px
  display-lg-mobile:
    fontFamily: "Onest"
    fontSize: 28px
    fontWeight: 600
    lineHeight: 34px
    letterSpacing: -0.35px
  headline-lg:
    fontFamily: "Onest"
    fontSize: 26px
    fontWeight: 600
    lineHeight: 32px
    letterSpacing: -0.25px
  headline-md:
    fontFamily: "Onest"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 26px
    letterSpacing: -0.15px
  title-md:
    fontFamily: "Onest"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: 0px
  body-lg:
    fontFamily: "Onest"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 23px
    letterSpacing: 0px
  body-md:
    fontFamily: "Onest"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
    letterSpacing: 0px
  body-sm:
    fontFamily: "Onest"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 18px
    letterSpacing: 0px
  label-lg:
    fontFamily: "Onest"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0px
  label-sm:
    fontFamily: "Onest"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0.4px
  mono-md:
    fontFamily: "Onest"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 18px
    letterSpacing: 0px
```

## Layout & Spacing

Diseño *mobile-first* de una columna con márgenes cómodos y controles táctiles (`44px`), escalando a contenedores editoriales centrados (`max-w-5xl` / `max-w-3xl`) en escritorio.

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 16px
  gutter-lg: 24px
  gutter-xl: 32px
  section: 48px
  page-margin: 24px
```

## Elevation & Depth

Superficies planas táctiles separadas por líneas finas de `1px` (`#D6D0C4`) y contraste tonal entre papel (`#F4EFE6`), superficie principal (`#FAF8F5`) y secundaria (`#EDE7DC`). Sin degradados ni sombras flotantes.

## Shapes

```yaml
rounded:
  sm: 4px
  DEFAULT: 6px
  md: 6px
  lg: 8px
  xl: 8px
  full: 9999px
```

## Motion & Micro-interaction

```yaml
motion:
  state-change:
    duration: 120ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 180ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
```

## Voice & Content Strategy

- **Idioma**: Español, tono técnico-editorial, directo y basado en evidencia territorial.

## Components

- `components/button.html`
- `components/card.html`
- `components/input-field.html`
- `components/badge.html`
- `components/alert.html`
- `components/accordion.html`
