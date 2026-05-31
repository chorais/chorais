# Grammar Reference

Authoritative grammar sources:
- `chord/grammar/Chord.g4`
- `spec/chord.ebnf`

## Core lexical rules
`IDENTIFIER` in ANTLR grammar:
```antlr
IDENTIFIER : [a-zA-Z_] [a-zA-Z0-9_-]* ;
```

Spec rule:
```ebnf
Identifier ::= Letter { Letter | Digit | "_" | "-" } ;
```

Implication: identifiers cannot contain dots.

## References
ANTLR:
```antlr
reference : mapKey (DOT mapKey)* ;
```

Spec:
```ebnf
Reference ::= ReferencePart { "." ReferencePart } ;
```

Implication: dotted references are first-class syntax.

## Name with version
```ebnf
NameWithVersion ::= Name "@" Version ;
```

`Name` is identifier-based; declaration names are strict (non-dotted).

## Scena invocation and transitions
Spec rules:
```ebnf
ScenaInvocationStmt ::= ("tool" | "memory") _ Identifier _ [ ScenaInvocationArgs ] ;
ScenaTransitionStmt ::= "goto" _ Identifier
                      | "when" _ Value _ "->" _ Identifier
                      | "on_error" _ Identifier ;
```

Implication: tool targets and stage names are strict identifiers.
