import { NextRequest, NextResponse } from 'next/server'

export async function GET(req: NextRequest) {
  const { searchParams } = new URL(req.url)
  const query = searchParams.get('query')
  const response = await fetch(
    `${process.env.NEXT_PUBLIC_API_BASE_URL}/sentiment?query=${query}`
  )
  const data = await response.json()
  return NextResponse.json(data)
}
