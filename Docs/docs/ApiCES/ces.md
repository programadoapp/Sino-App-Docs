# API language

Welcome to the [CES](https://github.com/programadoapp/Ces.Core) language documentation.  
This page describes the main programming syntaxes (CES) available for your project.

!!! info "🚧 Under Development"
    This Language is currently in beta and some features may be incomplete or unavailable. We are continuously working to improve and expand it.
---

# Introduction

CES is a scripting language created to add logic and interactivity to CSX components. It is interpreted and executed internally using C#. While CES is easy to learn, it introduces its own syntax and rules that differ from traditional programming languages, so reading the full documentation is recommended before getting started.

## Documentation Pages

| Page | Description |
|------|-------------|
| [Syntax](syntax.md) | Basic syntax rules of CES |
| [Variables](variables.md) | Variable declaration and updates |
| [Conditions](conditions.md) | Conditional statements (`if`, `else`) |
| [Functions](functions.md) | Creating and using functions |
| [Loops](loops.md) | Loop structures (`for`, `while`) |
| [Classes](classes.md) | Defining classes |
| [Objects](objects.md) | Creating object instances |
| [Operators](operators.md) | Arithmetic and logical operators |
| [Types](types.md) | Built-in CES types |
| [Modules Import](import.md) | Importing CES files |
| [Modules Include](include.md) | Loading external C# libraries |


## Basic example

```ces
Str message : "Hello World";
DisplayLog(message);
```

## Output

![console hello world](images/helloworld.png)