import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://api.nzela.dev/v1",
  apiKey: process.env.NZELA_API_KEY,
  defaultHeaders: { "X-Title": "NzelaExamplesTS" },
});

const res = await client.chat.completions.create({
  model: "anthropic/claude-sonnet-4.5",
  messages: [{ role: "user", content: "Design an idempotent ledger schema in PostgreSQL." }],
});
console.log(res.choices[0]?.message.content);
