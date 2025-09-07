import Head from 'next/head'
import Link from 'next/link'

export async function getStaticPaths(){
  try {
    const bySlug = await import('../public/data/by_slug.json')
    const data:any = (bySlug as any).default || bySlug
    const paths = Object.keys(data).map(slug=>({ params:{ slug }}))
    return { paths, fallback: false }
  } catch(e) {
    return { paths: [], fallback: false }
  }
}

export async function getStaticProps({ params }: any){
  const bySlug = await import('../public/data/by_slug.json')
  const data:any = (bySlug as any).default || bySlug
  const item = data[params.slug] || null
  return { props: { item } }
}

export default function Item({ item }: any){
  if(!item) return <main><p>Item not found.</p></main>
  return (
    <main>
      <Head>
        <title>{item.seo?.title || item.name}</title>
        <meta name="description" content={item.seo?.meta || ''} />
      </Head>
      <h1>{item.name}</h1>
      <p>{item.desc}</p>
      <p><a className="btn" href={item.url} rel="nofollow sponsored noopener" target="_blank">Try {item.name}</a></p>
      <p><Link href={`/category/${item.category}`}>More in {item.category}</Link></p>
      <div id="ad-slot" className="ad">Ad slot</div>
    </main>
  )
}
