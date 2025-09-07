import Link from 'next/link'
import Head from 'next/head'

export async function getStaticProps() {
  let items:any = {}
  try {
    const mod = await import('../public/data/by_cat.json')
    items = (mod as any).default || mod
  } catch(e) {}
  return { props: { items } }
}

export default function Home({ items }: any) {
  const cats = Object.keys(items || {})
  return (
    <main>
      <Head>
        <title>AI Directory</title>
        <meta name="description" content="Curated AI tools directory" />
      </Head>
      <h1>Curated AI Directory</h1>
      <p>Browse categories. New listings auto-added nightly.</p>
      {cats.length === 0 ? <p><i>No data yet. Run scripts to generate content.</i></p> : null}
      <ul>
        {cats.map((cat: string) => (
          <li key={cat}><Link href={`/category/${cat}`}>{cat}</Link></li>
        ))}
      </ul>
    </main>
  )
}
