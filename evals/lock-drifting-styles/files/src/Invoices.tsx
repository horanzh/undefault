export function Invoices({ rows, onPay }: { rows: { id: string; total: number; late: boolean }[]; onPay: (id: string) => void }) {
  return (
    <div className="panel">
      <h2 className="text-[19px] font-semibold mb-[13px]">Invoices</h2>
      {rows.map((r) => (
        <div key={r.id} className="card flex justify-between mt-[7px]">
          <span>{r.id}</span>
          {r.late && <span className="text-[#c0392b] text-[11px] rounded-[5px] bg-red-50">Late</span>}
          <button className="button-primary" onClick={() => onPay(r.id)}>Pay ${r.total}</button>
        </div>
      ))}
    </div>
  );
}
