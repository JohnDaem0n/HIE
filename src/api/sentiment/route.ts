import { NextRequest, NextResponse } from 'next/server'

export async function GET(req: NextRequest) {
  const query = new URL(req.url).searchParams.get('query')
  const response = await fetch(
    `${process.env.NEXT_PUBLIC_API_BASE_URL}/sentiment?query=${query}`
  )
  return NextResponse.json(await response.json())
}
