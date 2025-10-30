import { useState } from "react";
import axios from "axios";

export default function Login({ onLogin }) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const form = new URLSearchParams();
      form.append("username", username);
      form.append("password", password);
      const res = await axios.post("http://localhost:8000/token", form);
      localStorage.setItem("token", res.data.access_token);
      onLogin(res.data.access_token);
    } catch {
      setError("Credenziali non valide");
    }
  };

  return (
    <form onSubmit={handleSubmit} className="p-4 max-w-sm mx-auto">
      <input placeholder="Username" value={username} onChange={(e) => setUsername(e.target.value)} className="border p-1 w-full mb-2"/>
      <input type="password" placeholder="Password" value={password} onChange={(e) => setPassword(e.target.value)} className="border p-1 w-full mb-2"/>
      <button type="submit" className="bg-blue-500 text-white px-3 py-1 rounded w-full">Login</button>
      {error && <p className="text-red-500 mt-2">{error}</p>}
    </form>
  );
}
