#!/usr/bin/env python3
# 作者：朱晋
# 创建时间：2026-03-27
# TASK-ID: generate-character-images-3view

import json
import requests
import os

API_KEY = "8c405f4f-7f56-4edd-871c-541d03019f58"
MODEL_NAME = "doubao-seedream-4-5-251128"
API_URL = "https://ark.cn-beijing.volces.com/api/v3/images/generations"

def load_character_data():
    with open("/Users/zhujin/work/managent/character_images.json", "r", encoding="utf-8") as f:
        return json.load(f)

def save_character_data(data):
    with open("/Users/zhujin/work/managent/character_images.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def generate_image(prompt):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "n": 1,
        "size": "1920x1920"
    }
    
    response = requests.post(API_URL, headers=headers, json=payload)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"API调用失败: {response.status_code}")
        print(response.text)
        return None

def main():
    os.makedirs("/Users/zhujin/work/managent/character_images", exist_ok=True)
    
    character_data = load_character_data()
    
    for character in character_data["characters"]:
        character_id = character["id"]
        character_name = character["name"]
        prompt = character.get("visualPrompt", "")
        
        if not prompt:
            print(f"角色 {character_name} 缺少视觉提示词")
            continue
        
        combined_prompt = f"{prompt}"
        print(f"正在为角色 {character_name} 生成3视图图片...")
        print(f"提示词: {combined_prompt}")
        
        result = generate_image(combined_prompt)
        
        if result:
            image_url = result["data"][0]["url"]
            image_path = f"/Users/zhujin/work/managent/character_images/{character_name}_{character_id}_3view.png"
            
            image_response = requests.get(image_url)
            with open(image_path, "wb") as f:
                f.write(image_response.content)
            
            character["imagePath3View"] = image_path
            print(f"3视图图片已保存到: {image_path}")
        else:
            print(f"生成图片失败: {character_name}")
    
    save_character_data(character_data)
    print("所有角色3视图图片生成完成")

if __name__ == "__main__":
    main()
