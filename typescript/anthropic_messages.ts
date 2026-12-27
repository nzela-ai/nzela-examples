import Anthropic from "@anthropic-ai/sdk";

const anthropic = new Anthropic({
  baseURL: "https://api.nzela.dev",
  apiKey: process.env.NZELA_API_KEY,
});

const msg = await anthropic.messages.create({
  model: "anthropic/claude-sonnet-4.5",
  max_tokens: 512,
  messages: [{ role: "user", content: "Hello via native Anthropic Messages protocol on Nzela!" }],
});
console.log(msg.content);
