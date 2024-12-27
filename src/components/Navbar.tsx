import Link from 'next/link'

export default function Navbar() {
  return (
    <nav className="bg-gray-800 p-4">
      <div className="container mx-auto flex justify-between items-center">
        <Link href="/">
          <a className="text-white font-bold">Hybrid Investment Ecosystem</a>
        </Link>
        <div>
          <Link href="/dashboard">
            <a className="text-gray-300 hover:text-white mx-2">Dashboard</a>
          </Link>
          <Link href="/settings">
            <a className="text-gray-300 hover:text-white mx-2">Settings</a>
          </Link>
        </div>
      </div>
    </nav>
  )
}
