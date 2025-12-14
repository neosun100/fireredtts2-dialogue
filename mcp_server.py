#!/usr/bin/env python3
import os
import torch
import torchaudio
from typing import Optional, List
from fastmcp import FastMCP
from fireredtts2.fireredtts2 import FireRedTTS2
from gpu_manager import gpu_manager

mcp = FastMCP("FireRedTTS2")

PRETRAINED_DIR = os.getenv('PRETRAINED_DIR', './pretrained_models/FireRedTTS2')
DEVICE = 'cuda' if torch.cuda.is_available() else 'cpu'

def load_model():
    return FireRedTTS2(
        pretrained_dir=PRETRAINED_DIR,
        gen_type="dialogue",
        device=DEVICE,
        use_bf16=True
    )

@mcp.tool()
def generate_dialogue(
    text_list: List[str],
    prompt_wav_list: Optional[List[str]] = None,
    prompt_text_list: Optional[List[str]] = None,
    temperature: float = 0.9,
    topk: int = 30,
    output_path: str = "output_dialogue.wav"
) -> dict:
    """
    生成多人对话音频
    
    Args:
        text_list: 对话文本列表，格式如 ["[S1]你好", "[S2]你也好"]
        prompt_wav_list: 可选的提示音频路径列表，用于音色克隆
        prompt_text_list: 可选的提示文本列表，与 prompt_wav_list 对应
        temperature: 生成温度，控制随机性 (0.1-1.5)
        topk: Top-K 采样参数 (1-100)
        output_path: 输出音频文件路径
    
    Returns:
        包含状态和输出路径的字典
    """
    try:
        model = gpu_manager.get_model(load_model)
        
        audio = model.generate_dialogue(
            text_list=text_list,
            prompt_wav_list=prompt_wav_list,
            prompt_text_list=prompt_text_list,
            temperature=temperature,
            topk=topk
        )
        
        torchaudio.save(output_path, audio, 24000)
        gpu_manager.force_offload()
        
        return {
            'status': 'success',
            'output_path': output_path,
            'duration': audio.shape[1] / 24000
        }
    except Exception as e:
        gpu_manager.force_offload()
        return {
            'status': 'error',
            'error': str(e)
        }

@mcp.tool()
def generate_monologue(
    text: str,
    prompt_wav: Optional[str] = None,
    prompt_text: Optional[str] = None,
    temperature: float = 0.9,
    topk: int = 30,
    output_path: str = "output_monologue.wav"
) -> dict:
    """
    生成单人独白音频
    
    Args:
        text: 要合成的文本
        prompt_wav: 可选的提示音频路径，用于音色克隆
        prompt_text: 可选的提示文本，与 prompt_wav 对应
        temperature: 生成温度，控制随机性 (0.1-1.5)
        topk: Top-K 采样参数 (1-100)
        output_path: 输出音频文件路径
    
    Returns:
        包含状态和输出路径的字典
    """
    try:
        model = gpu_manager.get_model(load_model)
        
        kwargs = {'text': text, 'temperature': temperature, 'topk': topk}
        if prompt_wav:
            kwargs['prompt_wav'] = prompt_wav
            kwargs['prompt_text'] = prompt_text
        
        audio = model.generate_monologue(**kwargs)
        
        torchaudio.save(output_path, audio.cpu(), 24000)
        gpu_manager.force_offload()
        
        return {
            'status': 'success',
            'output_path': output_path,
            'duration': audio.shape[1] / 24000
        }
    except Exception as e:
        gpu_manager.force_offload()
        return {
            'status': 'error',
            'error': str(e)
        }

@mcp.tool()
def get_gpu_status() -> dict:
    """
    获取 GPU 状态信息
    
    Returns:
        包含 GPU 加载状态、空闲时间和显存使用的字典
    """
    return gpu_manager.get_status()

@mcp.tool()
def offload_gpu() -> dict:
    """
    强制释放 GPU 显存
    
    Returns:
        操作状态
    """
    gpu_manager.force_offload()
    return {'status': 'offloaded', 'message': 'GPU memory released'}

if __name__ == "__main__":
    mcp.run()
