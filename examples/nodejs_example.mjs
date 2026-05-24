/**
 * BlueEagle AI Gateway - Node.js 示例
 * 蓝鹰AI网关 Node.js 调用示例
 *
 * 官方网站: https://ahg.codes
 * API文档: https://ahg.codes
 */

import OpenAI from 'openai';

// ============================================
// 配置 | Configuration
// ============================================
const API_KEY = 'YOUR_API_KEY'; // 替换为你的蓝鹰API Key
const BASE_URL = 'https://ahg.codes/v1';

const client = new OpenAI({
  apiKey: API_KEY,
  baseURL: BASE_URL,
});

// ============================================
// 示例1: 基础对话 | Basic Chat Completion
// ============================================
async function basicChat() {
  const response = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'system', content: 'You are a helpful assistant.' },
      { role: 'user', content: '你好，请介绍一下蓝鹰AI网关的优势。' },
    ],
    temperature: 0.7,
    max_tokens: 1024,
  });

  console.log('=== 基础对话 ===');
  console.log(`回复: ${response.choices[0].message.content}`);
  console.log(`消耗Tokens: ${response.usage.total_tokens}`);
  console.log();
}

// ============================================
// 示例2: 流式输出 | Streaming Response
// ============================================
async function streamingChat() {
  console.log('=== 流式输出 ===');
  const stream = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [{ role: 'user', content: '写一首关于人工智能的短诗' }],
    stream: true,
  });

  for await (const chunk of stream) {
    const content = chunk.choices[0]?.delta?.content;
    if (content) {
      process.stdout.write(content);
    }
  }
  console.log('\n');
}

// ============================================
// 示例3: Claude模型调用 | Claude Model
// ============================================
async function claudeChat() {
  const response = await client.chat.completions.create({
    model: 'claude-3-5-sonnet-20241022',
    messages: [
      { role: 'user', content: 'Explain quantum computing in simple terms.' },
    ],
    temperature: 0.7,
    max_tokens: 1024,
  });

  console.log('=== Claude 3.5 Sonnet ===');
  console.log(`回复: ${response.choices[0].message.content}`);
  console.log();
}

// ============================================
// 示例4: Gemini模型调用 | Gemini Model
// ============================================
async function geminiChat() {
  const response = await client.chat.completions.create({
    model: 'gemini-2.5-pro',
    messages: [
      { role: 'user', content: 'What are the latest advances in AI?' },
    ],
    temperature: 0.7,
    max_tokens: 1024,
  });

  console.log('=== Gemini 2.5 Pro ===');
  console.log(`回复: ${response.choices[0].message.content}`);
  console.log();
}

// ============================================
// 示例5: 查看可用模型 | List Available Models
// ============================================
async function listModels() {
  const models = await client.models.list();
  console.log('=== 可用模型列表 ===');
  models.data.slice(0, 20).forEach((model) => {
    console.log(`  - ${model.id}`);
  });
  console.log(`  ... 共 ${models.data.length} 个模型可用`);
  console.log();
}

// ============================================
// 主函数 | Main
// ============================================
async function main() {
  console.log('🦅 蓝鹰AI网关 Node.js 示例 | BlueEagle AI Gateway Node.js Examples');
  console.log(`🌐 API Base URL: ${BASE_URL}`);
  console.log(`📋 官方网站: https://ahg.codes`);
  console.log('='.repeat(60));
  console.log();

  // 取消注释以运行各示例
  // await basicChat();
  // await streamingChat();
  // await claudeChat();
  // await geminiChat();
  // await listModels();

  console.log('✅ 请取消注释上方函数调用以运行示例');
  console.log('💡 获取API Key: https://ahg.codes');
}

main().catch(console.error);
