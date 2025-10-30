import DynamicTable from "./DynamicTable";

export default function Dashboard() {
  return (
    <div>
      <h1 className="text-2xl font-bold mb-4">Dashboard Impianti</h1>
      <DynamicTable
        endpoint="http://localhost:8000/impianti"
        columns={[
          { key: "nome", label: "Nome" },
          { key: "ubicazione", label: "Ubicazione" },
          { key: "tipologia", label: "Tipologia" },
          { key: "stato", label: "Stato" }
        ]}
      />
    </div>
  );
}
