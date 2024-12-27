export async function fetchSentiment(query: string) {
  const res = await fetch(`/api/sentiment?query=${query}`)
  return await res.json()
}

export async function executeTrade(
  pair: string,
  side: string,
  quantity: number
) {
  const res = await fetch('/api/bots', {
    method: 'POST',
    body: JSON.stringify({ pair, side, quantity }),
    headers: { 'Content-Type': 'application/json' },
  })
  return await res.json()
}
