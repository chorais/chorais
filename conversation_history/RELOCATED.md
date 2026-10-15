# RELOCATED

The historical governance corpus that was previously stored in this
directory has been relocated.

**All linked information now lives at:**

    .fugue/history/

The mapping is one-to-one: every path that used to read
`conversation_history/<X>` now reads `.fugue/history/<X>`.

The original location was retired non-destructively. A complete,
byte-identical copy of the corpus as it stood at retirement is also
preserved at:

    archive/conversation_history/

Details of the migration, including verification counts, are recorded in:

    .fugue/HISTORY_MIGRATION_REPORT.md