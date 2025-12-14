import gradio as gr
from fireredtts2.fireredtts2 import FireRedTTS2
from gpu_manager import gpu_manager
import torch
import torchaudio

def create_demo(pretrained_dir, device):
    def load_model():
        return FireRedTTS2(pretrained_dir=pretrained_dir, gen_type="dialogue", device=device, use_bf16=True)
    
    def generate_dialogue(text_list, prompt_wav_list, prompt_text_list, temperature, topk, use_clone):
        try:
            model = gpu_manager.get_model(load_model)
            
            texts = [t.strip() for t in text_list.split('\n') if t.strip()]
            
            if use_clone:
                prompts_wav = [p.strip() for p in prompt_wav_list.split('\n') if p.strip()]
                prompts_text = [p.strip() for p in prompt_text_list.split('\n') if p.strip()]
            else:
                prompts_wav = None
                prompts_text = None
            
            audio = model.generate_dialogue(
                text_list=texts,
                prompt_wav_list=prompts_wav,
                prompt_text_list=prompts_text,
                temperature=temperature,
                topk=topk
            )
            
            output_path = f"outputs/dialogue_{hash(text_list)}.wav"
            torchaudio.save(output_path, audio, 24000)
            
            return output_path, "✅ 生成成功"
        except Exception as e:
            return None, f"❌ 错误: {str(e)}"
    
    def generate_monologue(text, prompt_wav, prompt_text, temperature, topk, use_clone):
        try:
            model = gpu_manager.get_model(load_model)
            
            kwargs = {'text': text, 'temperature': temperature, 'topk': topk}
            if use_clone and prompt_wav:
                kwargs['prompt_wav'] = prompt_wav
                kwargs['prompt_text'] = prompt_text
            
            audio = model.generate_monologue(**kwargs)
            
            output_path = f"outputs/monologue_{hash(text)}.wav"
            torchaudio.save(output_path, audio.cpu(), 24000)
            
            return output_path, "✅ 生成成功"
        except Exception as e:
            return None, f"❌ 错误: {str(e)}"
    
    def get_gpu_status():
        status = gpu_manager.get_status()
        return f"{'🟢 已加载' if status['loaded'] else '⚪ 未加载'} | 显存: {status['gpu_memory']:.2f}GB | 空闲: {status['idle_time']:.0f}s"
    
    def offload_gpu():
        gpu_manager.force_offload()
        return "✅ GPU 已释放"
    
    with gr.Blocks(title="FireRedTTS2", theme=gr.themes.Soft()) as demo:
        gr.Markdown("# 🔥 FireRedTTS2 - 多人对话语音合成")
        
        with gr.Row():
            gpu_status_text = gr.Textbox(label="GPU 状态", value=get_gpu_status(), interactive=False)
            offload_btn = gr.Button("释放显存", size="sm")
        
        offload_btn.click(offload_gpu, outputs=gpu_status_text)
        
        with gr.Tabs():
            with gr.Tab("对话生成"):
                with gr.Row():
                    with gr.Column():
                        dialogue_text = gr.Textbox(
                            label="对话文本（每行一句，格式：[S1]文本）",
                            lines=10,
                            placeholder="[S1]你好，欢迎使用FireRedTTS2\n[S2]这个系统真不错"
                        )
                        dialogue_clone = gr.Checkbox(label="使用音色克隆", value=False)
                        
                        with gr.Group(visible=False) as clone_group:
                            dialogue_prompt_wav = gr.Textbox(
                                label="提示音频路径（每行一个）",
                                lines=3,
                                placeholder="examples/chat_prompt/zh/S1.flac\nexamples/chat_prompt/zh/S2.flac"
                            )
                            dialogue_prompt_text = gr.Textbox(
                                label="提示文本（每行一个）",
                                lines=3,
                                placeholder="[S1]提示文本1\n[S2]提示文本2"
                            )
                        
                        dialogue_clone.change(lambda x: gr.update(visible=x), dialogue_clone, clone_group)
                        
                        with gr.Row():
                            dialogue_temp = gr.Slider(0.1, 1.5, 0.9, label="Temperature", step=0.1)
                            dialogue_topk = gr.Slider(1, 100, 30, label="Top-K", step=1)
                        
                        dialogue_btn = gr.Button("生成对话", variant="primary")
                    
                    with gr.Column():
                        dialogue_audio = gr.Audio(label="生成的音频")
                        dialogue_status = gr.Textbox(label="状态")
                
                dialogue_btn.click(
                    generate_dialogue,
                    [dialogue_text, dialogue_prompt_wav, dialogue_prompt_text, dialogue_temp, dialogue_topk, dialogue_clone],
                    [dialogue_audio, dialogue_status]
                )
            
            with gr.Tab("独白生成"):
                with gr.Row():
                    with gr.Column():
                        mono_text = gr.Textbox(label="文本", lines=5, placeholder="输入要合成的文本")
                        mono_clone = gr.Checkbox(label="使用音色克隆", value=False)
                        
                        with gr.Group(visible=False) as mono_clone_group:
                            mono_prompt_wav = gr.File(label="提示音频")
                            mono_prompt_text = gr.Textbox(label="提示文本", lines=2)
                        
                        mono_clone.change(lambda x: gr.update(visible=x), mono_clone, mono_clone_group)
                        
                        with gr.Row():
                            mono_temp = gr.Slider(0.1, 1.5, 0.9, label="Temperature", step=0.1)
                            mono_topk = gr.Slider(1, 100, 30, label="Top-K", step=1)
                        
                        mono_btn = gr.Button("生成独白", variant="primary")
                    
                    with gr.Column():
                        mono_audio = gr.Audio(label="生成的音频")
                        mono_status = gr.Textbox(label="状态")
                
                mono_btn.click(
                    generate_monologue,
                    [mono_text, mono_prompt_wav, mono_prompt_text, mono_temp, mono_topk, mono_clone],
                    [mono_audio, mono_status]
                )
        
        gr.Markdown("""
        ### 使用说明
        - **对话生成**: 支持多人对话，每行一句，格式为 `[S1]文本`
        - **音色克隆**: 提供参考音频和文本，系统会模仿该音色
        - **随机音色**: 不提供参考音频，系统随机生成音色
        - **Temperature**: 控制生成的随机性，越高越随机
        - **Top-K**: 控制采样范围，越小越保守
        """)
    
    return demo
