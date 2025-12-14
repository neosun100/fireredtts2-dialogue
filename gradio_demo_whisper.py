import re
import gradio as gr
import numpy as np
from argparse import ArgumentParser
from fireredtts2.fireredtts2 import FireRedTTS2
import whisper

model: FireRedTTS2 = None
whisper_model = None

def initiate_model(pretrained_dir: str, device="cuda"):
    global model, whisper_model
    if model is None:
        model = FireRedTTS2(
            pretrained_dir=pretrained_dir,
            gen_type="dialogue",
            device=device,
        )
    if whisper_model is None:
        print("[INFO] Loading Whisper Turbo...")
        whisper_model = whisper.load_model("turbo", device=device)
        print("[INFO] Whisper Turbo Loaded")

def transcribe_audio(audio_path):
    if audio_path is None:
        return ""
    try:
        result = whisper_model.transcribe(audio_path, language="zh")
        return result["text"]
    except Exception as e:
        return f"识别失败: {str(e)}"

def generate_dialogue(
    text_list: str,
    voice_mode: str,
    s1_audio, s1_text: str,
    s2_audio, s2_text: str,
    s3_audio, s3_text: str,
    s4_audio, s4_text: str,
    temperature: float,
    topk: int,
):
    try:
        lines = []
        for line in text_list.strip().split('\n'):
            line = line.strip()
            if not line:
                continue
            if not re.match(r'^\[S[1-4]\]', line):
                speaker_id = (len(lines) % 2) + 1
                line = f"[S{speaker_id}]{line}"
            lines.append(line)
        
        if not lines:
            raise gr.Error("请输入对话文本")
        
        if voice_mode == "音色克隆":
            prompt_wav_list = []
            prompt_text_list = []
            
            speakers = [
                (s1_audio, s1_text, "[S1]"),
                (s2_audio, s2_text, "[S2]"),
                (s3_audio, s3_text, "[S3]"),
                (s4_audio, s4_text, "[S4]"),
            ]
            
            for audio, text, tag in speakers:
                if audio:
                    prompt_wav_list.append(audio)
                    if text:
                        if not text.startswith(tag):
                            text = f"{tag}{text}"
                        prompt_text_list.append(text)
                    else:
                        prompt_text_list.append(f"{tag}参考音频")
            
            if not prompt_wav_list:
                raise gr.Error("音色克隆模式需要至少上传一个参考音频")
            
            audio = model.generate_dialogue(
                text_list=lines,
                prompt_wav_list=prompt_wav_list,
                prompt_text_list=prompt_text_list,
                temperature=temperature,
                topk=topk,
            )
        else:
            audio = model.generate_dialogue(
                text_list=lines,
                temperature=temperature,
                topk=topk,
            )
        
        # 转换为正确的格式
        audio_np = audio.cpu().numpy().squeeze()
        
        # 确保是 1D 数组
        if audio_np.ndim > 1:
            audio_np = audio_np[0]
        
        # 归一化到 [-1, 1]
        audio_np = np.clip(audio_np, -1.0, 1.0)
        
        # 转换为 int16
        audio_int16 = (audio_np * 32767).astype(np.int16)
        
        return (24000, audio_int16)
    except Exception as e:
        import traceback
        print(f"错误: {traceback.format_exc()}")
        raise gr.Error(f"生成失败: {str(e)}")

def render_interface():
    with gr.Blocks(title="FireRedTTS-2") as page:
        gr.Markdown("# 🔥 FireRedTTS-2 对话生成")
        gr.Markdown("💡 支持最多 4 个说话人的对话生成")
        
        with gr.Row():
            with gr.Column(scale=1):
                text_input = gr.Textbox(
                    label="对话文本（每行一句，可加 [S1]-[S4] 标记）",
                    placeholder="[S1]你好，欢迎使用 FireRedTTS2\n[S2]这是一个很棒的语音合成系统\n[S1]支持多说话人对话\n[S2]非常强大",
                    lines=10
                )
                
                voice_mode = gr.Radio(
                    choices=["音色克隆", "随机音色"],
                    value="音色克隆",
                    label="音色模式"
                )
                
                with gr.Accordion("高级参数", open=False):
                    temperature = gr.Slider(0.1, 1.5, value=0.9, label="Temperature")
                    topk = gr.Slider(10, 100, value=30, step=1, label="Top-K")
                
                generate_btn = gr.Button("🎵 生成语音", variant="primary", size="lg")
            
            with gr.Column(scale=1):
                with gr.Group(visible=True) as clone_group:
                    gr.Markdown("### 🎤 说话人音频设置")
                    
                    with gr.Accordion("Speaker 1", open=True):
                        s1_audio = gr.Audio(label="参考音频", type="filepath")
                        with gr.Row():
                            s1_text = gr.Textbox(label="参考文本（可选）", scale=3)
                            s1_auto = gr.Button("🎤 识别", size="sm", scale=1)
                    
                    with gr.Accordion("Speaker 2", open=True):
                        s2_audio = gr.Audio(label="参考音频", type="filepath")
                        with gr.Row():
                            s2_text = gr.Textbox(label="参考文本（可选）", scale=3)
                            s2_auto = gr.Button("🎤 识别", size="sm", scale=1)
                    
                    with gr.Accordion("Speaker 3", open=False):
                        s3_audio = gr.Audio(label="参考音频", type="filepath")
                        with gr.Row():
                            s3_text = gr.Textbox(label="参考文本（可选）", scale=3)
                            s3_auto = gr.Button("🎤 识别", size="sm", scale=1)
                    
                    with gr.Accordion("Speaker 4", open=False):
                        s4_audio = gr.Audio(label="参考音频", type="filepath")
                        with gr.Row():
                            s4_text = gr.Textbox(label="参考文本（可选）", scale=3)
                            s4_auto = gr.Button("🎤 识别", size="sm", scale=1)
        
        with gr.Row():
            output_audio = gr.Audio(label="生成的音频")
        
        gr.Markdown("""
        ### 📖 使用说明
        1. **对话文本**：每行一句，可以加 [S1]、[S2]、[S3]、[S4] 标记，也可以不加（自动分配）
        2. **音色克隆**：为每个说话人上传参考音频，点击"🎤 识别"自动识别文本
        3. **随机音色**：系统自动生成随机音色，无需上传音频
        4. **生成语音**：点击按钮开始生成
        
        ### 💡 提示
        - 参考文本可以留空，系统会自动处理
        - 支持中文、英文等多语言
        - 最多支持 4 个说话人
        """)
        
        # 自动识别按钮
        s1_auto.click(transcribe_audio, [s1_audio], [s1_text])
        s2_auto.click(transcribe_audio, [s2_audio], [s2_text])
        s3_auto.click(transcribe_audio, [s3_audio], [s3_text])
        s4_auto.click(transcribe_audio, [s4_audio], [s4_text])
        
        # 生成按钮
        generate_btn.click(
            generate_dialogue,
            [text_input, voice_mode, s1_audio, s1_text, s2_audio, s2_text, 
             s3_audio, s3_text, s4_audio, s4_text, temperature, topk],
            [output_audio]
        )
        
        # 音色模式切换
        voice_mode.change(
            lambda m: gr.update(visible=(m == "音色克隆")),
            [voice_mode],
            [clone_group]
        )
    
    return page

def get_args():
    parser = ArgumentParser()
    parser.add_argument("--pretrained-dir", type=str, required=True)
    return parser.parse_args()

if __name__ == "__main__":
    args = get_args()
    initiate_model(args.pretrained_dir)
    print("[INFO] FireRedTTS-2 loaded")
    page = render_interface()
    page.launch(server_name="0.0.0.0", server_port=7860)
