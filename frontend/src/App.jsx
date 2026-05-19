import { useState, useEffect } from "react";
import ReactMarkdown from "react-markdown";

function App() {

  const [input, setInput] = useState("");
  const [category, setCategory] = useState("coding");
  const [result, setResult] = useState("");
  const [loading, setLoading] = useState(false);
  const [tone, setTone] = useState("professional");
  const [creativity, setCreativity] = useState(0.8);
  const [history, setHistory] = useState([]);
  const [score, setScore] = useState(null);

  useEffect(() => {

  const saved = localStorage.getItem("promptHistory");

  if (saved) {
    setHistory(JSON.parse(saved));
  }

}, []);
useEffect(() => {

  localStorage.setItem(
    "promptHistory",
    JSON.stringify(history)
  );

}, [history]);


const generatePrompt = async () => {
  setLoading(true);

  if (!input.trim()) {

  setResult("Please enter a prompt request.");
  setScore(null);
  setLoading(false);

  return;
}

try {

  const response = await fetch(
    "http://127.0.0.1:8000/generate",
    {
      method: "POST",

      headers: {
        "Content-Type": "application/json",
      },

      body: JSON.stringify({
  category,
  user_input: input,
  tone,
  creativity
}),
    }
  );

  const data = await response.json();

setResult("");

let text =
  data.generated_prompt ||
  data.detail ||
  "Something went wrong";

for (let i = 0; i < text.length; i++) {

  setTimeout(() => {

    setResult((prev) => prev + text[i]);

    if (i === text.length - 1) {

      setHistory((prev) => {

  if (prev.includes(input)) {
    return prev;
  }

  return [
  input,
  ...prev
].slice(0, 20);

});
    }

  }, i * 5);
}

setScore(data.score);

} catch (error) {

  setResult("Error generating prompt");

} finally {

  setLoading(false);

}
  };

  return (

    <div className="min-h-screen bg-gradient-to-br from-slate-950 via-slate-900 to-blue-950 text-white p-10">

      <div className="max-w-4xl mx-auto">

        <h1 className="text-5xl font-bold mb-6">
          AI Prompt Generator
        </h1>

        <p className="text-slate-400 mb-10">
          Generate production-quality AI prompts instantly.
        </p>

        <div className="bg-white/10 backdrop-blur-lg border border-white/10 p-6 rounded-3xl shadow-2xl">

          <textarea
  className="w-full h-40 p-4 rounded-xl bg-slate-700 text-white outline-none"
  placeholder="What do you want AI to do?"
  value={input}
  onChange={(e) => setInput(e.target.value)}
  onKeyDown={(e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      generatePrompt();
    }
  }}
/>

          <select
  className="w-full mt-4 p-3 rounded-xl bg-slate-700"
  value={category}
  onChange={(e) => setCategory(e.target.value)}
>
  <option value="coding">Coding</option>
  <option value="writing">Writing</option>
  <option value="study">Study</option>
  <option value="business">Business</option>
  <option value="image">Image Generation</option>
</select>

<select
  className="w-full mt-4 p-3 rounded-xl bg-slate-700"
  value={tone}
  onChange={(e) => setTone(e.target.value)}
>
  <option value="professional">Professional</option>
  <option value="creative">Creative</option>
  <option value="startup">Startup</option>
  <option value="academic">Academic</option>
  <option value="technical">Technical</option>
  <option value="concise">Concise</option>
</select>

<div className="mt-4">

  <label className="block mb-2 text-slate-300">
    Creativity Level: {creativity}
  </label>

  <input
    type="range"
    min="0"
    max="1"
    step="0.1"
    value={creativity}
    onChange={(e) => setCreativity(parseFloat(e.target.value))}
    className="w-full"
  />

</div>

          <button
  onClick={generatePrompt}
  disabled={loading}
  className="w-full mt-6 bg-gradient-to-r from-blue-500 to-cyan-500 hover:scale-[1.02] transition-all duration-300 p-4 rounded-2xl font-bold shadow-lg disabled:opacity-50"
>
  {
    loading
      ? "Generating..."
      : "Generate Prompt"
  }
</button>

<button
  onClick={() => {
    setInput("");
setResult("");
setScore(null);
  }}
  className="w-full mt-3 bg-red-500 hover:bg-red-600 p-4 rounded-2xl font-bold"
>
  Clear
</button>

        </div>

        {
  result && (

    <div className="mt-10 bg-slate-800 p-6 rounded-2xl">

      <div className="flex justify-between items-center mb-4">

        <h2 className="text-2xl font-bold">
          Generated Prompt
        </h2>

        <button
          onClick={() => navigator.clipboard.writeText(result)}
          className="bg-green-600 hover:bg-green-700 px-4 py-2 rounded-lg"
        >
          Copy
        </button>

      </div>

      {
    score !== null && (

      <div className="mb-4 bg-cyan-600 p-3 rounded-xl">
        Prompt Quality Score: {score}/100
      </div>
    )
  }

      <div
  className={`rounded-xl p-4 ${
    result.startsWith("Please")
      ? "bg-red-500/20 border border-red-500 text-red-300"
      : ""
  }`}
>

  <div className="prose prose-invert max-w-none">
    <ReactMarkdown>
      {result}
    </ReactMarkdown>
  </div>

</div>

    </div>
  )
}

<div className="mt-10">

  <h2 className="text-2xl font-bold mb-4">
    Prompt History
  </h2>

<button
  onClick={() => {

  if (window.confirm("Clear all prompt history?")) {

    setHistory([]);
    localStorage.removeItem("promptHistory");

  }

}}
  className="mb-4 bg-red-600 hover:bg-red-700 px-4 py-2 rounded-lg"
>
  Clear History
</button>

  {
  history.map((item, index) => (

    <div
      key={index}
      className="bg-slate-800 p-4 rounded-xl mb-4"
    >

      <p className="font-bold text-cyan-400">
        {item}
      </p>

    </div>
  ))
}

</div>

</div>

</div>
);
}

export default App;