import MapsTags from '../components/MapsTags'
import PageHeader from '../components/PageHeader'
import Rows from '../components/Rows'
import Section from '../components/Section'
import { programs } from '../data/content'

export default function ProjectsPage() {
  return (
    <>
      <PageHeader title="Our projects">
        <p>
          We’re just getting started. These are the first projects we plan to take on, starting in
          Pittsburgh. If you know this ground, tell us what we’re missing, who is already doing it,
          and where we could help most.
        </p>
      </PageHeader>

      <Section tone="paper">
        <Rows
          rows={programs.map((p) => ({
            label: `${p.number} · ${p.place}`,
            title: p.title,
            body: <><span className="block mb-4">{p.summary}</span><MapsTags letters={p.maps} /></>,
            to: `/projects/${p.slug}`,
          }))}
        />
      </Section>
    </>
  )
}
