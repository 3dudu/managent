#!/usr/bin/env python3
# 作者：朱晋
# 创建时间：2026-03-28
# TASK-ID: generate-video-v2

import json
import requests
import os
import sys
import time
import base64

API_KEY = "8c405f4f-7f56-4edd-871c-541d03019f58"
MODEL_NAME = "doubao-seedance-1-0-lite-i2v-250428"
CREATE_TASK_URL = "https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks"
QUERY_TASK_URL = "https://ark.cn-beijing.volces.com/api/v3/contents/generations/tasks"

def load_storyboard():
    """加载分镜数据"""
    with open("/Users/zhujin/work/managent/storyboard_scene_1.json", "r", encoding="utf-8") as f:
        return json.load(f)

def load_character_data():
    """加载角色数据"""
    with open("/Users/zhujin/work/managent/character_images.json", "r", encoding="utf-8") as f:
        return json.load(f)

def load_scene_data():
    """加载场景数据"""
    with open("/Users/zhujin/work/managent/script_analysis.json", "r", encoding="utf-8") as f:
        return json.load(f)

def generate_video_prompt(shot):
    """生成视频提示词"""
    shot_size = shot.get("shotSize", "")
    camera_movement = shot.get("cameraMovement", "")
    action_summary = shot.get("actionSummary", "")
    keyframes = shot.get("keyframes", [])
    dialogue = shot.get("dialogue", [])
    
    # 构建关键帧描述
    keyframe_descriptions = []
    for keyframe in keyframes:
        keyframe_descriptions.append(keyframe.get("visualPrompt", ""))
    
    # 构建对话描述
    dialogue_text = ""
    if dialogue:
        dialogue_lines = []
        for line in dialogue:
            character = line.get("character", "")
            value = line.get("value", "")
            dialogue_lines.append(f"{character}: {value}")
        dialogue_text = "，" + "，".join(dialogue_lines)
    
    # 生成提示词
    prompt = f"二次元风格视频，{shot_size}镜头，{camera_movement}运动，{action_summary}{dialogue_text}。"
    prompt += "起始画面：" + keyframe_descriptions[0] + "。"
    prompt += "结束画面：" + keyframe_descriptions[1] + "。"
    prompt += "视频需要流畅自然，符合二次元风格，色彩鲜明，动作流畅。"
    
    return prompt

def image_to_base64(image_path):
    """将图片转换为base64编码"""
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def create_video_task(prompt, character_image, scene_image, duration):
    """创建视频生成任务"""
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    # 将图片转换为base64
    character_image_base64 = image_to_base64(character_image)
    scene_image_base64 = image_to_base64(scene_image)
    
    payload = {
        "model": MODEL_NAME,
        "content": [
            {
                "type": "text",
                "text": prompt
            },
            {
                "type": "image_url",
                "image_url": {
                    "url": f"data:image/png;base64,{character_image_base64}"
                },
                "role": "reference_image"
            },
            {
                "type": "image_url",
                "image_url": {
                    "url": f"data:image/png;base64,{scene_image_base64}"
                },
                "role": "reference_image"
            }
        ],
        "parameters": {
            "duration": duration,
            "resolution": "1080p"
        }
    }
    
    print("正在创建视频生成任务...")
    response = requests.post(CREATE_TASK_URL, headers=headers, json=payload)
    
    if response.status_code == 200:
        result = response.json()
        task_id = result.get("id")
        print(f"任务创建成功，任务ID: {task_id}")
        return task_id
    else:
        print(f"创建任务失败: {response.status_code}")
        print(response.text)
        return None

def query_task_result(task_id):
    """查询任务结果"""
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    url = f"{QUERY_TASK_URL}/{task_id}"
    response = requests.get(url, headers=headers)
    
    if response.status_code == 200:
        return response.json()
    else:
        print(f"查询任务失败: {response.status_code}")
        print(response.text)
        return None

def wait_for_video(task_id, timeout=600):
    """等待视频生成完成"""
    print("等待视频生成完成...")
    start_time = time.time()
    
    while time.time() - start_time < timeout:
        result = query_task_result(task_id)
        
        if not result:
            print("查询任务结果失败，5秒后重试...")
            time.sleep(5)
            continue
        
        status = result.get("status")
        
        if status == "succeeded":
            print("视频生成成功！")
            return result
        elif status == "failed":
            print(f"视频生成失败: {result.get('error', '未知错误')}")
            return None
        elif status == "running":
            print("视频生成中，请稍候...")
            time.sleep(10)
        else:
            print(f"未知状态: {status}")
            time.sleep(5)
    
    print("等待超时")
    return None

def main():
    """主函数"""
    # 创建视频保存目录
    os.makedirs("/Users/zhujin/work/managent/video_output", exist_ok=True)
    
    # 加载数据
    storyboard = load_storyboard()
    character_data = load_character_data()
    scene_data = load_scene_data()
    
    # 提取角色图片路径
    character_images = {}
    for character in character_data.get("characters", []):
        character_images[character.get("name", "")] = character.get("imagePath", "")
    
    # 提取场景图片路径
    scene_images = {}
    for scene in scene_data.get("scenes", []):
        scene_images[scene.get("id", "")] = scene.get("imagePath", "")
    
    # 处理每个分镜
    for i, shot in enumerate(storyboard):
        shot_id = shot.get("id", "")
        scene_id = shot.get("sceneId", "")
        characters = shot.get("characters", [])
        duration = shot.get("interval", {}).get("duration", 5)
        
        print(f"\n=== 处理分镜 {i+1}/{len(storyboard)} ===")
        print(f"分镜ID: {shot_id}")
        print(f"场景ID: {scene_id}")
        print(f"角色: {characters}")
        print(f"时长: {duration}秒")
        
        # 生成视频提示词
        prompt = generate_video_prompt(shot)
        print("\n生成的视频提示词:")
        print(prompt)
        
        # 用户确认
        while True:
            confirm = input("\n确认使用此提示词生成视频吗？(y/n): ").strip().lower()
            if confirm == 'y':
                break
            elif confirm == 'n':
                # 重新生成提示词
                prompt = generate_video_prompt(shot)
                print("\n重新生成的视频提示词:")
                print(prompt)
            else:
                print("请输入 y 或 n")
        
        # 获取角色和场景图片
        character_image = ""
        if characters:
            character_name = characters[0]
            character_image = character_images.get(character_name, "")
        
        scene_image = scene_images.get(scene_id, "")
        
        if not character_image:
            print("错误：未找到角色图片")
            continue
        
        if not scene_image:
            print("错误：未找到场景图片")
            continue
        
        # 创建视频生成任务
        task_id = create_video_task(prompt, character_image, scene_image, duration)
        
        if not task_id:
            print("创建视频任务失败")
            continue
        
        # 等待视频生成完成
        result = wait_for_video(task_id)
        
        if result:
            # 保存视频
            content = result.get("content", [])
            video_url = ""
            if isinstance(content, list) and len(content) > 0:
                video_url = content[0].get("video_url", "")
            elif isinstance(content, dict):
                video_url = content.get("video_url", "")
            
            if video_url:
                video_path = f"/Users/zhujin/work/managent/video_output/shot_{shot_id}.mp4"
                
                print(f"\n正在下载视频...")
                video_response = requests.get(video_url)
                with open(video_path, "wb") as f:
                    f.write(video_response.content)
                
                print(f"视频已保存到: {video_path}")
            else:
                print("未找到视频URL")
        else:
            print("视频生成失败")
        
        # 用户确认是否继续
        while True:
            continue_confirm = input("\n是否继续生成下一个分镜？(y/n): ").strip().lower()
            if continue_confirm == 'y':
                break
            elif continue_confirm == 'n':
                print("视频生成任务已结束")
                return
            else:
                print("请输入 y 或 n")
    
    print("\n所有分镜视频生成完成！")

if __name__ == "__main__":
    main()
