# 🔦 Creating a Lantern Design

Create your first lantern/flashlight design in the Sino app using the `.csx` format.

---

## 🚀 Step 1 — Create a new project

![Create Project](Captura_de_tela_2026-05-09_105823.png)

---

## 📂 Step 2 — Open the `.csx` file

Double-click the upper-left black area of the screen and open your `.csx` file.

!!! warning "Possible bug 🐞"
    Opening the same file twice may cause an error when loading the document.

![Open File](2026-05-05-20-14-45.gif)

---

## ✏️ Step 3 — Enable edit mode

Double-click until the lock icon opens.

![Edit Mode](2026-05-05-20-33-02_(1).gif)

Once unlocked, the tool options will appear.

![Toolbar](image.png)

---

## 🧩 Step 4 — Create the flashlight shape

You can:

=== "Using the editor"

    Select the **Shape Tool** and start assembling the flashlight.

=== "Using CSX code"
```csx linenums="1"
@Page<bgcolor:#000 height:1080 width:1920> page:
    @Triangle N202605091419512897de77e51:
        smoothEdges:false
        border-width:0.0
        border-radius:0.0
        border-color:#00000000
        bgcolor:#ffff00
        rotate:92
        x:301.4
        y:-50.4
        width:908.3
        height:1205.0
        opacity:
            percent:20.0
        blur:
            x:12.0
            y:12.0
    @Circle N2026050914104525131fabca8:
        smoothEdges:false
        border-width:0.0
        border-radius:0.0
        border-color:#fffff652
        bgcolor:#fffff69b
        rotate:0
        x:663.6
        y:299.8
        width:264.6
        height:488.6
        blur:
            x:3.8
            y:3.8
    @Rect N20260509140541654913c829e:
        smoothEdges:true
        border-width:0.0
        border-radius:0.0
        border-color:#ff000000
        bgcolor:#ff1a2937
        rotate:0
        x:1081.6
        y:427.8
        width:791.9
        height:261.9
    @Polygons N20260509140640065513ae42f:
        Loading:
        Style:
            Format:"fill"
        BgColor:
            hex:#ff1a2937
    @Blush N2026050914172052879bf8616:
        Loading:
        Style:"Point"
        Color:#ffffd010
        Size:2.8
        x:0.0
        y:0.0
        width:100.0
        height:100.0
    @Rect N20260509142507669930ddf0a:
        smoothEdges:false
        border-width:0.0
        border-radius:0.0
        border-color:#ff000000
        bgcolor:#ff020201
        rotate:0
        x:1227.4
        y:506.5
        width:270.9
        height:113.1
    @Rect C2026050914261934312727a0f:
        smoothEdges:false
        border-width:0.0
        border-radius:0.0
        border-color:#ff000000
        bgcolor:#ffff1605
        rotate:0
        x:1241.3
        y:517.6
        width:184.8
        height:93.7
    @Label N20260509142647915b8462ab3:
        size:56.6
        Text:"on"
        smoothEdges:false
        border-width:0.8
        border-radius:15.3
        border-color:#ff000000
        bgcolor:#fffffdf8
        rotate:-88
        x:1127.9
        y:500.3
        width:100.0
        height:100.0
    @Label N20260509142813231826ccb46:
        size:56.6
        Text:"off"
        smoothEdges:false
        border-width:0.8
        border-radius:15.3
        border-color:#ff000000
        bgcolor:#fffffdf8
        rotate:-88
        x:1498.1
        y:499.8
        width:100.0
        height:100.0
```
---

## ✅ Final Result

And done!  
You now have your first CSX flashlight design inside the Sino app.

![Final Result](image%201.png)

---

## 💡 Tips

- Use blur effects to simulate light.
- Combine circles and triangles for realistic flashlights.
- Try different colors and opacity values.