#!/usr/bin/env python3
# 作者：朱晋
# 创建时间：2026-03-28
# TASK-ID: generate-scene-images

import json
import requests
import os

API_KEY = "8c405f4f-7f56-4edd-871c-541d03019f58"
MODEL_NAME = "doubao-seedream-4-5-251128"
API_URL = "https://ark.cn-beijing.volces.com/api/v3/images/generations"

def load_script_data():
    with open("/Users/zhujin/work/managent/script_analysis_with_scene_prompts.json", "r", encoding="utf-8") as f:
        return json.load(f)

def save_script_data(data):
    with open("/Users/zhujin/work/managent/script_analysis_with_scene_prompts.json", "w", encoding="utf-8") as f:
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
    os.makedirs("/Users/zhujin/work/managent/scene_images", exist_ok=True)
    
    script_data = load_script_data()
    
    for scene in script_data["scenes"]:
        scene_id = scene["id"]
        scene_location = scene["location"]
        prompt = scene.get("visualPrompt", "")
        
        if not prompt:
            print(f"场景 {scene_location} 缺少视觉提示词")
            continue
        
        print(f"正在为场景 {scene_location} 生成图片...")
        print(f"提示词: {prompt}")
        
        result = generate_image(prompt)
        
        if result:
            image_url = result["data"][0]["url"]
            image_path = f"/Users/zhujin/work/managent/scene_images/{scene_location}_{scene_id}.png"
            
            image_response = requests.get(image_url)
            with open(image_path, "wb") as f:
                f.write(image_response.content)
            
            scene["imagePath"] = image_path
            print(f"场景图片已保存到: {image_path}")
        else:
            print(f"生成图片失败: {scene_location}")
    
    save_script_data(script_data)
    print("所有场景图片生成完成")

if __name__ == "__main__":
    main()
