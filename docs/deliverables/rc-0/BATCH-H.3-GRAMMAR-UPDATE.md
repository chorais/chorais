# Grammar Updates (Batch H.3)

## Scena
Added optional `extends NameWithVersion` to `ScenaDecl`:
```ebnf
ScenaDecl = "scena" ">" NameWithVersion [ "extends" NameWithVersion ] ScenaBody ;
```

## Assembly
Added optional `extends NameWithVersion` to `AssemblyDecl`:
```ebnf
AssemblyDecl = "assembly" NameWithVersion [ "extends" NameWithVersion ] AssemblyBody ;
```

## Persona
Persona inheritance grammar was explicitly **deferred to Batch K**. No changes were made to persona grammar.
