#!/bin/sh
# VF-STYLE-02 model downloads (owner-authorized, free weights, official/trustworthy sources). Resumable.
M=/e/ComfyUI/models
LOG=/e/StarWars/visual-forge/style-lock/vfs02/logs/downloads.log
dl() { # url dest
  echo "$(date -Is) START $2 <- $1" >> $LOG
  for i in 1 2 3 4; do
    curl -L --fail -C - --retry 3 -s -o "$2.part" "$1" && mv "$2.part" "$2" && break
    sleep $((i*10))
  done
  if [ -f "$2" ]; then echo "$(date -Is) DONE $2 $(stat -c %s "$2") bytes" >> $LOG; else echo "$(date -Is) FAIL $2" >> $LOG; fi
}
HF=https://huggingface.co
dl "$HF/OnomaAIResearch/Illustrious-XL-v1.1/resolve/main/Illustrious-XL-v1.1.safetensors" "$M/checkpoints/Illustrious-XL-v1.1.safetensors" &
dl "$HF/Laxhar/noobai-XL-1.1/resolve/main/NoobAI-XL-v1.1.safetensors" "$M/checkpoints/NoobAI-XL-v1.1.safetensors" &
dl "$HF/Lykon/DreamShaper/resolve/main/DreamShaperXL1.0Alpha2_fixedVae_half_00001_.safetensors" "$M/checkpoints/DreamShaperXL1.0Alpha2_fixedVae_half_00001_.safetensors" &
dl "https://civitai.com/api/download/models/1055511" "$M/checkpoints/_Cheyenne_2.0_VAE_Baked_.fp16.safetensors" &
wait
dl "$HF/Comfy-Org/Qwen-Image-2.1/resolve/main/vae/qwen_image_2.1_vae_bf16.safetensors" "$M/vae/qwen_image_2.1_vae_bf16.safetensors" &
dl "$HF/Comfy-Org/Qwen-Image-2.1/resolve/main/diffusion_models/qwen_image_2.1_turbo_bf16.safetensors" "$M/diffusion_models/qwen_image_2.1_turbo_bf16.safetensors" &
dl "$HF/Comfy-Org/Qwen-Image-2.1/resolve/main/text_encoders/qwen3vl_8b_bf16.safetensors" "$M/text_encoders/qwen3vl_8b_bf16.safetensors" &
wait
echo "$(date -Is) ALL FINISHED" >> $LOG
