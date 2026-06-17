"""
蓝鹰AI网关 (BlueEagle AI Gateway) - Python 调用示例
支持模型：GPT-4o, Claude 4 Sonnet, Gemini 2.5 Pro 等
"""

from openai import OpenAI

# ========== 配置 ==========
API_KEY = "YOUR_API_KEY"  # 替换为你的 API Key（在 ahg.codes 控制台获取）
BASE_URL = "https://ahg.codes/v1"

# ========== 初始化客户端 ==========
client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL,
)


def chat_completion_example():
    """基础对话示例"""
    print("=" * 50)
    print("基础对话示例 | Basic Chat Completion")
    print("=" * 50)

    response = client.chat.completions.create(
        model="gpt-4o",  # 支持: gpt-4o, claude-4-sonnet, gemini-2.5-pro 等
        messages=[
            {"role": "system", "content": "你是一个专业的AI助手。"},
            {"role": "user", "content": "请用一句话介绍蓝鹰AI网关的核心优势。"},
        ],
        temperature=0.7,
        max_tokens=500,
    )

    print(f"\n模型: {response.model}")
    print(f"回答: {response.choices[0].message.content}")
    print(f"Token用量: 输入={response.usage.prompt_tokens}, 输出={response.usage.completion_tokens}")
    print(f"总Token: {response.usage.total_tokens}")


def streaming_example():
    """流式输出示例"""
    print("\n" + "=" * 50)
    print("流式输出示例 | Streaming Response")
    print("=" * 50)

    stream = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "user", "content": "请写一首关于AI的短诗。"},
        ],
        stream=True,
    )

    print("\n流式输出: ", end="")
    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print("\n")


def multi_model_example():
    """多模型切换示例"""
    print("\n" + "=" * 50)
    print("多模型切换示例 | Multi-Model Switching")
    print("=" * 50)

    models = ["gpt-4o", "claude-4-sonnet", "gemini-2.5-pro"]
    question = "1+1等于几？请简短回答。"

    for model in models:
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": question}],
                max_tokens=50,
            )
            answer = response.choices[0].message.content.strip()
            print(f"\n[{model}] {answer}")
        except Exception as e:
            print(f"\n[{model}] 调用失败: {e}")


def list_models_example():
    """查看可用模型列表"""
    print("\n" + "=" * 50)
    print("可用模型列表 | Available Models")
    print("=" * 50)

    models = client.models.list()
    for model in models.data:
        print(f"  - {model.id}")


if __name__ == "__main__":
    # 运行示例（请先替换 API_KEY）
    chat_completion_example()
    streaming_example()
    multi_model_example()
    # list_models_example()  # 取消注释以查看所有可用模型
