import argparse
import torch
from unsloth import FastLanguageModel
from peft import PeftModel

ap = argparse.ArgumentParser()
ap.add_argument("--base_model", default="unsloth/Llama-3.2-3B-Instruct")
ap.add_argument("--adapter", default="runs/clm_adapter")
ap.add_argument("--prompt", default="### Godot version: 4\n\nFile name: Player/Player.gd\n```gdscript\nextends CharacterBody3D\n\n@export var speed := 6.0\n\nfunc _physics_process(delta: float) -> void:\n    var dir = Vector3.ZERO\n    if Input.is_action_pressed(\"move_right\"):\n        dir.x += 1\n    if Input.is_action_pressed(\"move_left\"):\n        dir.x -= 1\n    if Input.is_action_pressed(\"move_forward\"):\n        dir.z -= 1\n    if Input.is_action_pressed(\"move_back\"):\n        dir.z += 1\n    dir = dir.normalized()\n\n    velocity.x = dir.x * speed\n    velocity.z = dir.z * speed\n    # complete here\n```")
ap.add_argument("--max_new_tokens", type=int, default=160)
ap.add_argument("--temperature", type=float, default=0.2)
args = ap.parse_args()

model, tokenizer = FastLanguageModel.from_pretrained(
    model_name=args.base_model,
    max_seq_length=2048,
    load_in_4bit=True,
)
model = PeftModel.from_pretrained(model, args.adapter)
FastLanguageModel.for_inference(model)

inputs = tokenizer(args.prompt, return_tensors="pt").to("cuda")
out = model.generate(**inputs, max_new_tokens=args.max_new_tokens, temperature=args.temperature, top_p=0.9)
print(tokenizer.decode(out[0], skip_special_tokens=True))
