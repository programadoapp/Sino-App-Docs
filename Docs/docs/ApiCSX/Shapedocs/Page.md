# Page

## Description

The Page class inherits from the Content class and is used to create a page on the surface of the [SkCanvas](https://learn.microsoft.com/en-us/dotnet/api/skiasharp.skcanvas?view=skiasharp-3.119), also allowing the organization and rendering of other components inside it.

**How to use**

```
@Page<bgcolor:#000 height:1080 width:1920> page:
    @Label tc:
       x:350
       y:500
       color:#FFF
       size:60
       Text:"0°c"
```

{% include "ApiCSX/Shapedocs/shape.md" %}