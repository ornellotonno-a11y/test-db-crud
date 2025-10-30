import { useState, useEffect } from "react";
import axios from "axios";

export default function DynamicTable({ endpoint, columns }) {
  const [data, setData] = useState([]);
  const [form, setForm] = useState({});

  const token = localStorage.getItem("token");

  useEffect(() => { fetchData(); }, []);

  const fetchData = async () => {
    const res = await axios.get(endpoint, { headers: { Authorization: `Bearer ${token}` } });
    setData(res.data);
  };

  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });
  const handleCreate = async () => { await axios.post(endpoint, form, { headers: { Authorization: `Bearer ${token}` } }); setForm({}); fetchData(); };
  const handleDelete = async (id) => { await axios.delete(`${endpoint}/${id}`, { headers: { Authorization: `Bearer ${token}` } }); fetchData(); };

  return (
    <div className="p-4">
      <h2 className="text-xl font-bold mb-2">{endpoint}</h2>
      <div className="mb-2 flex space-x-2">
        {columns.map((col) => <input key={col.key} name={col.key} placeholder={col.label} value={form[col.key] || ""} onChange={handleChange} className="border p-1 rounded" />)}
        <button onClick={handleCreate} className="bg-blue-500 text-white px-3 rounded">Crea</button>
      </div>
      <table className="w-full border-collapse border border-gray-300">
        <thead>
          <tr>{columns.map((col) => <th key={col.key} className="border px-2 py-1">{col.label}</th>)}<th className="border px-2 py-1">Azioni</th></tr>
        </thead>
        <tbody>
          {data.map((row) => (
            <tr key={row.id}>
              {columns.map((col) => <td key={col.key} className="border px-2 py-1">{row[col.key]}</td>)}
              <td className="border px-2 py-1"><button onClick={() => handleDelete(row.id)} className="bg-red-500 text-white px-2 rounded">Elimina</button></td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
