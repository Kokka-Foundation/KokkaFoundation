import { useParams } from 'react-router-dom'
import MapsTags from '../components/MapsTags'
import PageHeader from '../components/PageHeader'
import Rows from '../components/Rows'
import Section from '../components/Section'
import Split from '../components/Split'
import { programs, researchTracks } from '../data/content'
import NotFoundPage from './NotFoundPage'

export default function ProjectPage() {
  const { slug } = useParams()
  const index = programs.findIndex((p) => p.slug === slug)
  if (index < 0) return <NotFoundPage />
  const p = programs[index]
  const prev = programs[(index - 1 + programs.length) % programs.length]
  const next = programs[(index + 1) % programs.length]
  const isLab = p.slug === 'kokka-lab'

  return (
    <>
      <PageHeader title={p.title} parent={{ to: '/projects', label: 'Projects' }}>
        <p>{p.summary}</p>
        <p className="text-sm text-ink-muted">Work on this hasn’t started yet.</p>
        <MapsTags letters={p.maps} />
      </PageHeader>

      <Section tone="paper">
        <Split title="The problem" intro={<p className="text-lg">{p.problem}</p>}>
          <p className="text-lg leading-relaxed mb-6">What we’d like to try:</p>
          <Rows rows={p.work.map((w, i) => ({ label: String(i + 1).padStart(2, '0'), body: <span className="text-lg">{w}</span> }))} />
        </Split>
      </Section>

      {isLab && (
        <>
          <Section tone="dark">
            <Split title="What we want to find out" intro={<p>In the order we plan to take them on.</p>}>
              <Rows rows={researchTracks.map((t, i) => ({ label: String(i + 1).padStart(2, '0'), title: t.title, body: t.body }))} />
            </Split>
          </Section>
        </>
      )}

      <Section tone="dark">
        <Rows
          rows={[
            { label: 'Previous', title: prev.title, to: `/projects/${prev.slug}` },
            { label: 'Next', title: next.title, to: `/projects/${next.slug}` },
            { label: 'Projects', title: 'All projects', to: '/projects' },
          ]}
        />
      </Section>
    </>
  )
}
