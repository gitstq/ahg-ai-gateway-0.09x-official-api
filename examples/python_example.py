"""
BlueEagle AI Gateway - Python 示例
蓝鹰AI网关 Python 调用示例

官方网站: https://ahg.codes
API文档: https://ahg.codes
"""

from openai import OpenAI

# ============================================
# 配置 | Configuration
# ============================================
API_KEY = "YOUR_API_KEY"  # 替换为你的蓝鹰API Key | Replace with your BlueEagle API Key
BASE_URL = "https://ahg.codes/v1"

# 初始化客户端 | Initialize client
client = OpenAI(api_key=API_KEY, base_url=BASE_URL)


# ============================================
# 示例1: 基础对话 | Basic Chat Completion
# ============================================
def basic_chat():
    """基础对话示例"""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "你好，请介绍一下蓝鹰AI网关的优势。"}
        ],
        temperature=0.7,
        max_tokens=1024
    )
    print("=== 基础对话 ===")
    print(f"回复: {response.choices[0].message.content}")
    print(f"消耗Tokens: {response.usage.total_tokens}")
    print()


# ============================================
# 示例2: 流式输出 | Streaming Response
# ============================================
def streaming_chat():
    """流式输出示例"""
    print("=== 流式输出 ===")
    stream = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "user", "content": "写一首关于人工智能的短诗"}
        ],
        stream=True
    )
    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print("\n")


# ============================================
# 示例3: Claude模型调用 | Claude Model
# ============================================
def claude_chat():
    """Claude模型调用示例"""
    response = client.chat.completions.create(
        model="claude-3-5-sonnet-20241022",
        messages=[
            {"role": "user", "content": "Explain quantum computing in simple terms."}
        ],
        temperature=0.7,
        max_tokens=1024
    )
    print("=== Claude 3.5 Sonnet ===")
    print(f"回复: {response.choices[0].message.content}")
    print()


# ============================================
# 示例4: Gemini模型调用 | Gemini Model
# ============================================
def gemini_chat():
    """Gemini模型调用示例"""
    response = client.chat.completions.create(
        model="gemini-2.5-pro",
        messages=[
            {"role": "user", "content": "What are the latest advances in AI?"}
        ],
        temperature=0.7,
        max_tokens=1024
    )
    print("=== Gemini 2.5 Pro ===")
    print(f"回复: {response.choices[0].message.content}")
    print()


# ============================================
# 示例5: 多轮对话 | Multi-turn Conversation
# ============================================
def multi_turn_chat():
    """多轮对话示例"""
    messages = [
        {"role": "system", "content": "你是一个专业的编程助手。"},
        {"role": "user", "content": "请用Python写一个快速排序算法。"},
    ]

    # 第一轮
    response1 = client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
        temperature=0.3
    )
    assistant_reply = response1.choices[0].message.content
    print("=== 多轮对话 - 第一轮 ===")
    print(f"助手: {assistant_reply}\n")

    # 第二轮（追问）
    messages.append({"role": "assistant", "content": assistant_reply})
    messages.append({"role": "user", "content": "这个算法的时间复杂度是多少？"})

    response2 = client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
        temperature=0.3
    )
    print("=== 多轮对话 - 第二轮 ===")
    print(f"助手: {response2.choices[0].message.content}\n")


# ============================================
# 示例6: 查看可用模型 | List Available Models
# ============================================
def list_models():
    """查看可用模型列表"""
    models = client.models.list()
    print("=== 可用模型列表 ===")
    for model in models.data[:20]:  # 显示前20个
        print(f"  - {model.id}")
    print(f"  ... 共 {len(models.data)} 个模型可用")
    print()


# ============================================
# 主函数 | Main
# ============================================
if __name__ == "__main__":
    print("🦅 蓝鹰AI网关 Python 示例 | BlueEagle AI Gateway Python Examples")
    print(f"🌐 API Base URL: {BASE_URL}")
    print(f"📋 官方网站: https://ahg.codes")
    print("=" * 60)
    print()

    # 取消注释以运行各示例 | Uncomment to run each example
    # basic_chat()
    # streaming_chat()
    # claude_chat()
    # gemini_chat()
    # multi_turn_chat()
    # list_models()

    print("✅ 请取消注释上方函数调用以运行示例")
    print("💡 获取API Key: https://ahg.codes")
