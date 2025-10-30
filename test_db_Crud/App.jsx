import { useState } from "react";
import Login from "./Login";
import Dashboard from "./Dashboard";

function App() {
  const [token, setToken] = useState(localStorage.getItem("token") || null);

  if (!token) return <Login onLogin={setToken} />;

  return (
    <div className="p-4">
      <button onClick={() => { localStorage.removeItem("token"); setToken(null); }} className="bg-red-500 text-white px-3 py-1 rounded mb-4">Logout</button>
      <Dashboard />
    </div>
  );
}

export default App;
