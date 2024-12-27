import { NextRequest, NextResponse } from 'next/server'

export async function POST(req: NextRequest) {
  const body = await req.json()
  const response = await fetch(
    `${process.env.NEXT_PUBLIC_API_BASE_URL}/ml/predict`,
    {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    }
  )
  return NextResponse.json(await response.json())
}
