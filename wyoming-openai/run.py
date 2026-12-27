#!/usr/bin/env python3
"""Home Assistant add-on entrypoint for wyoming_openai."""

import json
import os
import sys
from pathlib import Path

OPTIONS_PATH = Path("/data/options.json")


def main() -> None:
    opts = json.loads(OPTIONS_PATH.read_text(encoding="utf-8"))
    url = str(opts["openai_url"]).strip().rstrip("/")
    api_key = str(opts["api_key"]).strip()
    if not api_key:
        sys.exit("ERROR: api_key option must be set")

    stt_model = str(opts.get("stt_model", "qwen3-asr")).strip()
    stt_models_env = "STT_REALTIME_MODELS" if opts.get("stt_realtime") else "STT_MODELS"
    env = os.environ.copy()
    env.update(
        {
            "WYOMING_URI": "tcp://0.0.0.0:10300",
            "WYOMING_LANGUAGES": str(opts.get("languages", "de en")).strip(),
            "WYOMING_LOG_LEVEL": str(opts.get("log_level", "INFO")).strip(),
            "STT_OPENAI_URL": url,
            "STT_OPENAI_KEY": api_key,
            stt_models_env: stt_model,
            "TTS_OPENAI_URL": url,
            "TTS_OPENAI_KEY": api_key,
            "TTS_STREAMING_MODELS": str(opts.get("tts_model", "qwen3-tts")).strip(),
            "TTS_VOICES": str(opts.get("tts_voices", "clara marcus")).strip(),
            "TTS_CONCURRENT_REQUESTS": "1",
            "TTS_EXTRA_BODY": json.dumps(
                {"response_format": str(opts.get("tts_response_format", "wav")).strip()}
            ),
        }
    )
    stt_prompt = str(opts.get("stt_prompt") or "").strip()
    if stt_prompt:
        env["STT_PROMPT"] = stt_prompt
    if opts.get("stt_temperature") is not None:
        env["STT_TEMPERATURE"] = str(opts["stt_temperature"])
    if opts.get("tts_gain_db") is not None:
        env["TTS_GAIN_DB"] = str(opts["tts_gain_db"])
    os.execvpe(sys.executable, [sys.executable, "-m", "wyoming_openai"], env)


if __name__ == "__main__":
    main()
