export default function PortfolioCard({
  title,
  balance,
}: {
  title: string
  balance: number
}) {
  return (
    <div className="bg-white shadow-md rounded p-4">
      <h3 className="font-bold">{title}</h3>
      <p>Balance: ${balance.toFixed(2)}</p>
    </div>
  )
}
