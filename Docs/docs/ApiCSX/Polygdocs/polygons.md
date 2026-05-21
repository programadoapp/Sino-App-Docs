# Polygons

## Description

With the Polygons component you can create free forms in the [SkCanva](https://learn.microsoft.com/en-us/dotnet/api/skiasharp.skcanvas?view=skiasharp-3.119) interface.

```
@Polygons N20260509140640065513ae42f:
        Loading:
        Style:
            Format:"fill"
        BgColor:
            hex:#ff1a2937
```

!!! info "🚧 Under Development"
    We will add more features soon.
    
## Property Component

| Property   | Type  | Description      |
| ---------- | ----- | ---------------- |
| Loading    | Str   | load the binary Ecsx file through the relative path.  |
| Style      | Str   | the Polygons style to be drawn |
| BgColor      | Hex   | Polygons color |

## Functions Component

## BgColor

Creates a BgColor on the Polygons.

### Example

```csx
BgColor:
    hex:#ff1a2937
```

|Property| Type          |Description|
|-------- | -----------  |--------------|
|hex       |	Hex	| Color Polygons|

## Style

Creates a Style on the Polygons.

### Example

```csx
Style:
    Format:"stroke"
```

|Format   |Description|
|-------- | ----------- |
|stroke	| create the polygons without filling|
|fill   |create the polygons with fill	|
