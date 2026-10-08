from chord.parser.ast import parse_chord_text
from chord.ir.builder import IRBuilder

TEST_CHORD_SCENA_INHERITANCE = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}
assembly Main@1.0 {}
chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}

scena > BaseFlow@1.0 {
    run { chorus: Suite@1.0 }
    metadata {
        owner: "platform-team"
        default_timeout: 30
    }

    providers {
        llm: { provider: "openai-gpt4" }
    }

    stage Start {
        tool greet_user(text: "hello", provider_id: "llm")
        goto End
    }

    stage End {}
}

scena > ChildFlow@1.0 extends BaseFlow@1.0 {
    metadata {
        owner: "support-team"
    }

    providers {
        llm: { provider: "openai-gpt4o" }
        search: { provider: "google" }
    }

    stage Start {
        tool greet_user(text: "hi there", provider_id: "llm")
        goto End
    }

    stage Escalate {
        tool escalate_to_human(reason: "manual", provider_id: "internal")
        goto End
    }
}
"""

ast = parse_chord_text(TEST_CHORD_SCENA_INHERITANCE)
file_ir = IRBuilder().build_file_ir(ast)
print(file_ir.scenas["ChildFlow@1.0"].origins)
