from huggingface_hub import snapshot_download

MODEL_REPOSITORY = "xiaoyao9184/Qwen2.5-0.5B-Instruct-onnx-genai"

MODEL_REVISION = "main"

MODEL_VARIANT = "cpu_and_mobile/cpu-int4-rtn-block-32-acc-level-4"

snapshot_download(
    repo_id=MODEL_REPOSITORY,
    revision=MODEL_REVISION,
    local_dir="/download",
    allow_patterns=[
        f"{MODEL_VARIANT}/*",
        "LICENSE",
    ],
)