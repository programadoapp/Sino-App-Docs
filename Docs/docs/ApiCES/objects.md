# Objects

Objects are instances created from classes.

An object allows you to access class variables and functions.

---

## Creating an Object

Use `Inst` to create an object from a class.

```ces
Inst example : myclass();
```

This creates a new object named `example`.

---

## Accessing Variables

Use the dot (`.`) operator to access object variables.

```ces
DisplayLog(example.x);
```

Output:

```text
100
```

---

## Updating Variables

You can modify variables after the object is created.

```ces
example.x += 200;
```

Now the value becomes:

```text
300
```

---

## Calling Functions

Use the dot (`.`) operator to call object functions.

```ces
example.execute();
```

Output:

```text
hello world 300
```

---

## Complete Example

```ces
class myclass {
    Int x : 100;

    func execute(){
        DisplayLog("hello world " + x);
    }
}

Inst example : myclass();

example.x += 200;
example.execute();
```

Output:

![object example](images/Objectexample.png)

---

## Multiple Objects

Each object has its own values.

```ces
Inst a : myclass();
Inst b : myclass();

a.x = 10;
b.x = 50;
```

In this case:

- `a.x` = 10
- `b.x` = 50

They are independent.

---

## Notes

!!! warning

    You cannot access a class variable directly without creating an object.