/**
 * 蓝鹰AI网关 (BlueEagle AI Gateway) - Node.js 调用示例
 * 支持模型：GPT-4o, Claude 4 Sonnet, Gemini 2.5 Pro 等
 */

import OpenAI from "openai";

// ========== 配置 ==========
const API_KEY = "YOUR_API_KEY"; // 替换为你的 API Key（在 ahg.codes 控制台获取）
const BASE_URL = "https://ahg.codes/v1";

// ========== 初始化客户端 ==========
const client = new OpenAI({
  apiKey: API_KEY,
  baseURL: BASE_URL,
});

// ========== 基础对话示例 ==========
async function chatCompletionExample() {
  console.log("=".repeat(50));
  console.log("基础对话示例 | Basic Chat Completion");
  console.log("=".repeat(50));

  const response = await client.chat.completions.create({
    model: "gpt-4o", // 支持: gpt-4o, claude-4-sonnet, gemini-2.5-pro 等
    messages: [
      { role: "system", content: "你是一个专业的AI助手。" },
      { role: "user", content: "请用一句话介绍蓝鹰AI网关的核心优势。" },
    ],
    temperature: 0.7,
    max_tokens: 500,
  });

  console.log(`\n模型: ${response.model}`);
  console.log(`回答: ${response.choices[0].message.content}`);
  console.log(
    `Token用量: 输入=${response.usage.prompt_tokens}, 输出=${response.usage.completion_tokens}`
  );
}

// ========== 流式输出示例 ==========
async function streamingExample() {
  console.log("\n" + "=".repeat(50));
  console.log("流式输出示例 | Streaming Response");
  console.log("=".repeat(50));

  const stream = await client.chat.completions.create({
    model: "gpt-4o",
    messages: [{ role: "user", content: "请写一首关于AI的短诗。" }],
    stream: true,
  });

  process.stdout.write("\n流式输出: ");
  for await (const chunk of stream) {
    const content = chunk.choices[0]?.delta?.content || "";
    process.stdout.write(content);
  }
  console.log("\n");
}

// ========== 多模型切换示例 ==========
async function multiModelExample() {
  console.log("\n" + "=".repeat(50));
  console.log("多模型切换示例 | Multi-Model Switching");
  console.log("=".repeat(50));

  const models = ["gpt-4o", "claude-4-sonnet", "gemini-2.5-pro"];
  const question = "1+1等于几？请简短回答。";

  for (const model of models) {
    try {
      const response = await client.chat.completions.create({
        model,
        messages: [{ role: "user", content: question }],
        max_tokens: 50,
      });
      console.log(`\n[${model}] ${response.choices[0].message.content.trim()}`);
    } catch (error) {
      console.log(`\n[${model}] 调用失败: ${error.message}`);
    }
  }
}

// ========== 运行 ==========
async function main() {
  // 运行示例（请先替换 API_KEY）
  await chatCompletionExample();
  await streamingExample();
  await multiModelExample();
}

main().catch(console.error);
