# Types

CES uses typed variables.  
Each variable must declare a type before its name.

---

## Syntax

The type is declared before the variable name.

```ces
Int age : 18;
String name : "Thiago";
```

---

## Available Types

| Type | Description |
|------|-------------|
| `Int` | Integer numbers |
| `Float` | Decimal numbers |
| `Str` | Text values |
| `Bool` | Boolean values |
| `Inst` | Object instances |
| `Hex` | value of Color |
| `List` | Ordered collection of values |
| `Dict` | Key-value collection |

---

## Int

The `Int` type stores whole numbers.

```ces
Int score : 100;
DisplayLog(score);
```

Output:

```text
100
```

---

## Float

The `Float` type stores decimal numbers.

```ces
Float pi : 3.14;
DisplayLog(pi);
```

Output:

```text
3.14
```

---

## Str

The `Str` type stores text.

```ces
String message : "hello world";
DisplayLog(message);
```

Output:

```text
hello world
```

---

## Hex

The `Hex` type stores color.

```ces
Hex Green : #FF0;
DisplayLog(Green);
```

Output:

```text
#ffffff00
```

---

## Bool

The `Bool` type stores `true` or `false`.

```ces
Bool active : true;
DisplayLog(active);
```

Output:

```text
true
```

---

## Inst

The `Inst` type stores an object created from a class.

```ces
class Person {
    Str name : "John";
}

Inst p : Person();
DisplayLog(p.name);
```

Output:

```text
John
```

---

## List

The `List` type stores multiple values in order.

### Example

```ces
List friends : ["Paulo", "Pedro", "João"];

DisplayLog(friends[0]);
DisplayLog(friends[1]);
DisplayLog(friends[2]);
```

Output:

```text
Paulo
Pedro
João
```

### Nested Lists

```ces
List data : [[1, 2], [3, 4]];

DisplayLog(data[0][0]);
```

Output:

```text
1
```

### Count Property

```ces
List friends : ["Paulo", "Pedro", "João"];

DisplayLog(friends.count);
```

Output:

```text
3
```

---

## Dict

The `Dict` type stores key-value pairs.

### Example

```ces
Dict table : { "rice" : 100 , "bean" : 500 };

DisplayLog(table["bean"]);
```

Output:

```text
500
```

### Nested Values

```ces
Dict data : { "nums" : [10, 20, 30] };

DisplayLog(data["nums"][1]);
```

Output:

```text
20
```

### Count Property

```ces
Dict table : { "arroz" : 100 , "milho" : 500 };

DisplayLog(table.count);
```

Output:

```text
2
```

---

## Complete Example

```ces
Str player : "Lucena";
Int score : 250;
Bool alive : true;
Hex tractor_color: #0F0;
List inventory : ["book", "shield", "potion"];
Dict stats : { "hp" : 100, "mana" : 50 };

DisplayLog("Name: " + player);
DisplayLog("___________________________");
DisplayLog("score: " + score);
DisplayLog("___________________________");
DisplayLog("alive: " + alive);
DisplayLog("___________________________");
DisplayLog("tractor_color: " + tractor_color);
DisplayLog("___________________________");
DisplayLog("current item: " + inventory[0]);
DisplayLog("___________________________");
DisplayLog("hp: " + stats["hp"]);
DisplayLog("_______inventory_______");
for(Int i : 0; i < inventory.count; i += 1){
    DisplayLog("--------------------");
    DisplayLog(inventory[i]);
}
DisplayLog("___________________________");
```

Output:

```
Name: Lucena
___________________________
score: 250
___________________________
alive active: True
___________________________
tractor_color: #ff00ff00
___________________________
current item: book
___________________________
hp: 100
_______inventory_______
--------------------
book
--------------------
shield
--------------------
potion
___________________________
```
---

## Notes

!!! note

    Type names are case-sensitive.

    Use `Int`, not `int`.