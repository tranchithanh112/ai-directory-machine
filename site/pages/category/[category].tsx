import Link from 'next/link'

export async function getStaticPaths(){
  try {
    const byCat = await import('../../public/data/by_cat.json')
    const data:any = (byCat as any).default || byCat
    const paths = Object.keys(data).map((category:string)=>({ params:{ category }}))
    return { paths, fallback: false }
  } catch(e) {
    return { paths: [], fallback: false }
  }
}

export async function getStaticProps({ params }: any){
  const byCat = await import('../../public/data/by_cat.json')
  const data:any = (byCat as any).default || byCat
  const items = data[params.category] || []
  return { props: { category: params.category, items } }
}

export default function Cat({ category, items }: any){
  return (
    <main>
      <h1>Category: {category}</h1>
      <ul>
        {items.map((i:any)=> (
          <li key={i.slug}>
            <Link href={`/${i.slug}`}>{i.name}</Link>
          </li>
        ))}
      </ul>
    </main>
  )
}
